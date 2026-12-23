"""Sandboxed scoring.

Primary scorer: the repository's own sandbox image and runner.py, unchanged, with the same
equality rule as function_detective.utils.validate_function_logic. We call it directly
instead of through that helper to keep per-case results, to separate a slow Docker start
from non-terminating code, and to add memory/process limits.

Secondary scorer ("compat"): same image, but calls the function named `solution`, supports
recursion/top-level helpers, and exposes all harmless built-ins. It is a sensitivity check
for the known limits of runner.py and never replaces the primary result.
"""
import json
import subprocess
import uuid

COMPAT_SOURCE = r'''
import json, sys, builtins, typing
blocked = {"open", "input", "exec", "eval", "compile", "__import__", "breakpoint", "exit", "quit", "help"}
p = json.load(sys.stdin)
b = {k: v for k, v in vars(builtins).items() if k not in blocked}
b["print"] = lambda *a, **k: None
for n in ("List", "Dict", "Tuple", "Set", "Optional", "Union", "Any"):
    b[n] = getattr(typing, n)
g = {"__builtins__": b, "__name__": "submission"}
try:
    exec(p["guessed_code"], g)
    f = g.get("solution") or next(v for k, v in g.items() if not k.startswith("__") and callable(v))
    out = []
    for a in p["test_cases"]:
        try:
            r = f(*a); json.dumps(r); out.append(r)
        except Exception:
            out.append("__ERROR__")
    print(json.dumps({"status": "ok", "results": out}))
except BaseException as e:
    print(json.dumps({"status": "error", "error": repr(e)}))
'''

HEALTH_CODE = "def solution(x):\n    return x + 1"


class SandboxInfrastructureError(RuntimeError):
    pass


class DockerSandbox:
    name = "docker"

    def __init__(self, image, timeout_s=30):
        self.image, self.timeout_s = image, timeout_s

    def _docker(self, *args, timeout=60, **kw):
        try:
            return subprocess.run(["docker", *args], text=True, capture_output=True, timeout=timeout, **kw)
        except FileNotFoundError as exc:
            raise SandboxInfrastructureError("docker not found on PATH") from exc

    def image_id(self):
        try:
            r = self._docker("image", "inspect", "--format", "{{.Id}}", self.image)
        except subprocess.TimeoutExpired as exc:
            raise SandboxInfrastructureError("docker did not answer") from exc
        if r.returncode:
            raise SandboxInfrastructureError(r.stderr.strip() or "sandbox image missing")
        return r.stdout.strip()

    def execute(self, payload, compat=False):
        """Return the runner's stdout. Raises subprocess.TimeoutExpired on timeout."""
        name = f"matched-{uuid.uuid4().hex[:12]}"
        cmd = ["run", "--rm", "--name", name, "--network", "none", "--memory", "512m",
               "--pids-limit", "64", "--cpus", "1", "--read-only", "--cap-drop", "ALL", "-i"]
        if compat:
            cmd += ["--entrypoint", "python", self.image, "-I", "-c", COMPAT_SOURCE]
        else:
            cmd += [self.image]
        try:
            r = self._docker(*cmd, input=payload, timeout=self.timeout_s)
        except subprocess.TimeoutExpired:
            subprocess.run(["docker", "kill", name], capture_output=True, timeout=30)
            raise
        if r.returncode in (125, 126, 127):
            raise SandboxInfrastructureError(r.stderr.strip()[:500])
        return r.stdout

    def health(self):
        try:
            out = self.execute(json.dumps({"guessed_code": HEALTH_CODE, "test_cases": [[1]]}))
            return json.loads(out) == {"status": "ok", "results": [2]}
        except (SandboxInfrastructureError, subprocess.TimeoutExpired, ValueError):
            return False


def score(sandbox, code, cases, compat=False):
    """Score code on all cases. Verdict: pass | wrong_output | runtime_error | load_error | timeout | no_result."""
    payload = json.dumps({"guessed_code": code, "test_cases": [c["args"] for c in cases]})
    try:
        stdout = sandbox.execute(payload, compat=compat)
    except subprocess.TimeoutExpired:
        if not sandbox.health():
            raise SandboxInfrastructureError("sandbox timed out and failed its health check")
        return {"verdict": "timeout", "passed": [False] * len(cases), "outputs": None, "error": "timeout"}
    try:
        response = json.loads(stdout.strip())
    except ValueError:
        # Killed (e.g. memory limit) or broken: only blame the code if the sandbox is healthy.
        if not sandbox.health():
            raise SandboxInfrastructureError("sandbox returned no JSON and failed its health check")
        return {"verdict": "no_result", "passed": [False] * len(cases), "outputs": None, "error": stdout[:300]}
    if response.get("status") != "ok" or len(response.get("results", [])) != len(cases):
        return {"verdict": "load_error", "passed": [False] * len(cases), "outputs": None,
                "error": str(response.get("error"))}
    outputs = response["results"]
    passed = [c["expected"] == o for c, o in zip(cases, outputs)]
    if all(passed):
        verdict = "pass"
    elif any(o == "__ERROR__" and not p for o, p in zip(outputs, passed)):
        verdict = "runtime_error"
    else:
        verdict = "wrong_output"
    return {"verdict": verdict, "passed": passed, "outputs": outputs, "error": None}
