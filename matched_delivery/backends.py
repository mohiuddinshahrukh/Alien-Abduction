"""Model backends: local Ollama over HTTP, and a deterministic scripted one for tests."""
import json
import time
import urllib.error
import urllib.parse
import urllib.request


class BackendInfrastructureError(RuntimeError):
    pass


class OllamaBackend:
    """Local only. A non-loopback URL is refused, so no paid or remote API can be reached."""

    def __init__(self, base_url, tag, timeout_s=600):
        host = urllib.parse.urlparse(base_url).hostname
        if host not in ("127.0.0.1", "localhost", "::1"):
            raise ValueError(f"refusing non-local model endpoint: {base_url}")
        self.base_url, self.tag, self.timeout_s = base_url.rstrip("/"), tag, timeout_s
        self._open = urllib.request.build_opener(urllib.request.ProxyHandler({})).open

    def _call(self, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base_url + path, data=data, headers={"Content-Type": "application/json"})
        try:
            with self._open(req, timeout=self.timeout_s) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as exc:
            raise BackendInfrastructureError(f"HTTP {exc.code}: {exc.read()[:300]!r}") from exc
        except (OSError, ValueError) as exc:
            raise BackendInfrastructureError(f"{type(exc).__name__}: {exc}") from exc

    def describe(self):
        tags = self._call("/api/tags").get("models", [])
        match = [m for m in tags if self.tag in (m.get("name"), m.get("model"))]
        if not match:
            raise BackendInfrastructureError(f"model {self.tag} is not installed in Ollama")
        show = self._call("/api/show", {"model": self.tag})
        return {"tag": self.tag, "digest": match[0].get("digest"), "size_bytes": match[0].get("size"),
                "ollama_version": self._call("/api/version").get("version"),
                "details": show.get("details"), "parameters": show.get("parameters"),
                "template": show.get("template"), "system": show.get("system")}

    def loaded(self):
        return self._call("/api/ps").get("models", [])

    def chat(self, messages, max_tokens, decoding, context=None):
        options = {k: decoding[k] for k in ("temperature", "top_k", "top_p", "repeat_penalty", "seed", "num_ctx")}
        options["num_predict"] = max_tokens
        start = time.monotonic()
        r = self._call("/api/chat", {"model": self.tag, "messages": messages, "stream": False,
                                     "keep_alive": "30m", "options": options})
        if not r.get("done") or "message" not in r:
            raise BackendInfrastructureError("incomplete response from Ollama")
        return {"text": r["message"].get("content", ""), "finish_reason": r.get("done_reason"),
                "wall_s": time.monotonic() - start,
                "usage": {k: r.get(k) for k in ("prompt_eval_count", "prompt_eval_duration", "eval_count",
                                                "eval_duration", "load_duration", "total_duration")}}


class ScriptedBackend:
    """reply_fn(messages, context) -> str | (str, finish_reason) | raises."""

    def __init__(self, reply_fn):
        self.reply_fn, self.calls = reply_fn, []

    def describe(self):
        return {"tag": "scripted", "digest": None}

    def loaded(self):
        return []

    def chat(self, messages, max_tokens, decoding, context=None):
        self.calls.append({"messages": [dict(m) for m in messages], "max_tokens": max_tokens, "context": context})
        out = self.reply_fn(messages, context)
        text, reason = out if isinstance(out, tuple) else (out, "stop")
        return {"text": text, "finish_reason": reason, "wall_s": 0.0, "usage": {}}
