"""Run functions on the fixed inputs inside the existing Docker image and return behaviour fingerprints.

Each batch runs in two fresh containers. Python's hash seed differs between them, so a function whose output depends
on set order or randomness is caught as non-deterministic.
"""
import json
import subprocess
import uuid

from common import CONFIG, RETURN_TYPE, original, probes

RUNNER = r'''
import builtins, copy, hashlib, json, os, select, signal, sys, time, typing
p = json.load(sys.stdin)
sys.set_int_max_str_digits(0)
blocked = {"open", "input", "exec", "eval", "compile", "__import__", "breakpoint", "exit", "quit", "help"}
B = {k: v for k, v in vars(builtins).items() if k not in blocked}
B["print"] = lambda *a, **k: None
for n in ("List", "Dict", "Tuple", "Set", "Optional", "Union", "Any"):
    B[n] = getattr(typing, n)
def canon(v):
    t = type(v).__name__
    return t + ":" + (hex(v) if type(v) is int else repr(v))
def work(code, name):
    g = {"__builtins__": B, "__name__": "candidate"}
    try:
        exec(code, g)
        f = g[name]
    except BaseException as e:
        return {"status": "load_error", "error": repr(e)[:200]}
    outs, errs, types, first, right, sample_err = [], 0, set(), [], 0, None
    for i, a in enumerate(p["probes"]):
        try:
            v = f(*copy.deepcopy(a)); types.add(type(v).__name__); outs.append(canon(v)); right += type(v).__name__ == p["type"]
        except Exception as e:
            v = None; errs += 1; outs.append("ERR")
            if i < p["n_sample"]: sample_err = sample_err or repr(e)[:200]
        if i < p["n_sample"]: first.append(v)
    try: json.dumps(first)
    except Exception: first = [repr(x) for x in first]
    return {"status": "ok", "fp": hashlib.sha256("\n".join(outs).encode()).hexdigest()[:20], "errors": errs, "right": right, "sample_error": sample_err,
            "types": sorted(types), "sample": first, "constant": len(set(outs)) == 1}
res = []
for item in p["items"]:
    r, w = os.pipe(); pid = os.fork()
    if pid == 0:
        os.close(r)
        try: s = json.dumps(work(item["code"], item["name"]))
        except BaseException as e: s = json.dumps({"status": "crash", "error": repr(e)[:200]})
        with os.fdopen(w, "w") as h: h.write(s)
        os._exit(0)
    os.close(w); buf = b""; end = time.time() + p["limit_s"]; out = None
    while True:
        left = end - time.time()
        if left <= 0 or not select.select([r], [], [], left)[0]:
            os.kill(pid, signal.SIGKILL); out = {"status": "too_slow"}; break
        d = os.read(r, 65536)
        if not d: break
        buf += d
    os.close(r); os.waitpid(pid, 0)
    if out is None:
        try: out = json.loads(buf)
        except ValueError: out = {"status": "crash", "error": "no output"}
    res.append(out)
print(json.dumps(res))
'''


def _run(payload, timeout_s):
    name = f"sampling-{uuid.uuid4().hex[:12]}"
    cmd = ["docker", "run", "--rm", "--name", name, "--network", "none", "--memory", "768m", "--pids-limit", "64",
           "--cpus", "2", "--read-only", "--cap-drop", "ALL", "-i", "--entrypoint", "python", CONFIG["sandbox_image"],
           "-I", "-c", RUNNER]
    try:
        r = subprocess.run(cmd, input=payload, text=True, capture_output=True, timeout=timeout_s)
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "kill", name], capture_output=True)
        raise
    if r.returncode:
        raise RuntimeError(f"sandbox failed ({r.returncode}): {r.stderr[-500:]}")
    return json.loads(r.stdout)


def evaluate(sig, items, limit_s=10):
    """Add status, fingerprint and "counts" to extracted functions.

    counts: right number of parameters, deterministic, and a result of the right type on at least half of the fixed
            inputs. Errors and wrong types elsewhere are part of the behaviour. Used for the main result, so that
            max(items), which only fails on an empty list, is not lost.
    status "valid": the paper's stricter rules (exact parameter names, no error on the stored sample inputs) plus the
            right type on every input. Used as a sensitivity check.
    """
    params = original(sig)["functions"][0]["params"]
    n_sample = len(original(sig)["functions"][0]["sample_runs"])
    out, run = [dict(x) for x in items], []
    for x in out:
        x["counts"] = False
        if x["error"]:
            x["status"] = "syntax_error"
        elif len(x["params"]) != len(params) or "*" in x["params"]:
            x["status"] = "wrong_parameters"
        else:
            run.append(x)
    if run:
        payload = json.dumps({"items": [{"code": x["code"], "name": x["name"]} for x in run], "probes": probes(sig),
                              "n_sample": n_sample, "limit_s": limit_s, "type": RETURN_TYPE[sig]})
        a, b = (_run(payload, 60 + limit_s * len(run)) for _ in range(2))
        for x, r, s in zip(run, a, b, strict=True):
            x.update({k: v for k, v in r.items() if k != "error"})
            x["error"] = r.get("error")
            if r["status"] == "ok":
                if s.get("status") != "ok" or s["fp"] != r["fp"]:
                    x["status"] = "nondeterministic"
                    continue
                x["counts"] = 2 * r["right"] >= len(probes(sig))
                if x["params"] != params:
                    x["status"] = "other_parameter_names"
                elif r["sample_error"]:
                    x["status"] = "sample_error"
                elif r["types"] != [RETURN_TYPE[sig]]:
                    x["status"] = "wrong_return_type"
                else:
                    x["status"] = "valid"
    return out
