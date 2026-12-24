"""Ask the local model for lists of functions. Appends every raw reply to runs/<name>/lists.jsonl; can resume."""
import argparse
import json
import sys
import time
from datetime import datetime, timezone

from common import CONFIG, HERE, ROOT, SIGNATURES, prompt, read_lists, sha

sys.path.insert(0, str(ROOT))
from matched_delivery.backends import OllamaBackend  # noqa: E402  (refuses any non-local address)


def jobs(role):
    """Interleaved, so an interrupted run covers all signatures equally."""
    for i in range(CONFIG["lists_per_signature"][role]):
        for j, sig in enumerate(SIGNATURES):
            yield sig, i, CONFIG["seed_base"][role] + i * len(SIGNATURES) + j


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("role", choices=list(CONFIG["seed_base"]))
    ap.add_argument("--approve-main", action="store_true")
    a = ap.parse_args()
    if a.role == "main" and not a.approve_main:
        sys.exit("The main run needs the author's explicit approval (--approve-main).")
    m = CONFIG["model"]
    backend = OllamaBackend(m["base_url"], m["tag"], m["request_timeout_s"])
    info = backend.describe()
    if not info["digest"].startswith(m["expected_digest_prefix"]):
        sys.exit("Installed model differs from the configured one.")
    identity = {"config": CONFIG, "prompts": {s: prompt(s) for s in SIGNATURES}, "model_digest": info["digest"],
                "ollama_version": info["ollama_version"]}
    out = HERE / "runs" / a.role
    out.mkdir(parents=True, exist_ok=True)
    meta = out / "run.json"
    if meta.exists():
        if json.loads(meta.read_text()) != identity:
            sys.exit("Configuration, prompt or model changed since this run started. Refusing to mix.")
    else:
        meta.write_text(json.dumps(identity, indent=2) + "\n")
    ledger = out / "lists.jsonl"
    done = {(r["signature_key"], r["index"]) for r in read_lists(ledger)}
    for sig, i, seed in jobs(a.role):
        if (sig, i) in done:
            continue
        text = prompt(sig)
        for attempt in range(3):  # connection problems only; a bad reply is kept
            try:
                r = backend.chat([{"role": "user", "content": text}], CONFIG["max_tokens"], {**CONFIG["decoding"], "seed": seed})
                break
            except RuntimeError as exc:
                print("connection problem:", exc, flush=True)
                if attempt == 2:
                    raise
                time.sleep(5)
        row = {"signature_key": sig, "index": i, "seed": seed, "prompt_sha256": sha(text),
               "finished_at": datetime.now(timezone.utc).isoformat(), "connection_retries": attempt, **r}
        with open(ledger, "a") as h:
            h.write(json.dumps(row) + "\n")
        print(f"{sig} #{i}: {r['usage'].get('eval_count')} tokens, {r['wall_s']:.0f} s, {r['finish_reason']}", flush=True)


if __name__ == "__main__":
    main()
