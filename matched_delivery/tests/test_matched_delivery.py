import copy
import http.server
import json
import re
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from matched_delivery import analyze, build_manifests, prompts, run, trace
from matched_delivery.backends import BackendInfrastructureError, OllamaBackend, ScriptedBackend
from matched_delivery.common import HERE, REPO, canonical, load_json, manifest_hash, read_jsonl
from matched_delivery.parsing import classify_continuation, parse_final
from matched_delivery.sandbox import DockerSandbox, SandboxInfrastructureError, score
from matched_delivery.tests.local_sandbox import TrustedLocalSandbox

CONFIG = load_json(HERE / "config.json")
MANIFESTS = {n: load_json(HERE / "manifests" / f"{n}.json") for n in ("pilot", "main_25", "main_50")}
REASONING = {n: load_json(HERE / "manifests" / f"{n}_reasoning.json") for n in MANIFESTS}
FUNCTIONS = build_manifests.load_functions()
ENV = {"model": {"digest": "test", "tag": "scripted"}, "sandbox_image_id": "test", "code_sha256": "test",
       "git_commit": None, "git_dirty": None}


def solve(code):
    return f"SOLVE:\n```python\n{code}\n```"


def truth_table_code(target):
    """Hand-made solution: a lookup table over the evaluation cases."""
    params = ", ".join(prompts.param_names(target["signature"]))
    table = {repr(c["args"]): c["expected"] for c in target["evaluation_cases"]}
    return f"def solution({params}):\n    return {table!r}[str([{params}])]"


def perfect(target):
    return lambda messages, ctx: solve(truth_table_code(target)) if "SOLVE:" in messages[-1]["content"] else "NEXT:"


def play(target, arm, reply, sandbox=None, config=CONFIG):
    backend, sandbox = ScriptedBackend(reply), sandbox or TrustedLocalSandbox()
    return run.run_episode(target, arm, backend, sandbox, config, sleep=lambda s: None), backend, sandbox


def examples_in(messages):
    return re.findall(r"^Example \d+: .*$", "\n".join(m["content"] for m in messages if m["role"] == "user"), re.M)


class Delivery(unittest.TestCase):
    """The plan's acceptance checks."""

    def test_sequential_gets_ten_items_one_per_turn_and_upfront_gets_the_same_order(self):
        for manifest in [*MANIFESTS.values(), *REASONING.values()]:
            for t in manifest["targets"]:
                seq, b_seq, _ = play(t, "sequential", lambda m, c: "NEXT:")
                up, b_up, _ = play(t, "upfront", lambda m, c: "no")
                self.assertEqual(len(b_seq.calls), 10)
                self.assertEqual(len(b_up.calls), 1)
                for k, call in enumerate(b_seq.calls, 1):
                    self.assertEqual(len(examples_in(call["messages"])), k)
                    self.assertEqual("SOLVE:" in call["messages"][-1]["content"], k == 10)
                self.assertEqual(examples_in(b_seq.calls[-1]["messages"]), examples_in(b_up.calls[0]["messages"]))
                strip = lambda ep: [(s["item"], s["args"], s["expected"]) for s in ep["evidence_seen"]]
                self.assertEqual(strip(seq), strip(up))
                self.assertEqual([s["turn"] for s in seq["evidence_seen"]], list(range(1, 11)))

    def test_history_is_preserved(self):
        _, backend, _ = play(MANIFESTS["pilot"]["targets"][0], "sequential", lambda m, c: f"NEXT: {c['turn']}")
        last = backend.calls[-1]["messages"]
        self.assertEqual([m["role"] for m in last], ["user", "assistant"] * 9 + ["user"])
        self.assertEqual([m["content"] for m in last[1::2]], [f"NEXT: {i}" for i in range(1, 10)])

    def test_early_solve_is_logged_never_executed_and_does_not_end_the_episode(self):
        t = MANIFESTS["pilot"]["targets"][1]
        early = solve("def solution(x):\n    return 'EARLY'")
        def reply(m, c):
            return early if c["turn"] == 3 else perfect(t)(m, c)
        ep, backend, sandbox = play(t, "sequential", reply)
        self.assertEqual(len(backend.calls), 10)
        self.assertEqual(ep["continuation_violations"], [{"turn": 3, "kind": "early_solve"}])
        self.assertTrue(ep["success"])
        self.assertFalse(ep["protocol_clean"])
        self.assertFalse(any("EARLY" in code for code in sandbox.executed))

    def test_only_the_schedule_differs_between_arms(self):
        for t in MANIFESTS["main_50"]["targets"] + REASONING["main_50"]["targets"]:
            up, seq = t["user_messages"]["upfront"][0], t["user_messages"]["sequential"]
            task = up.split("\n\nAll 10 examples")[0]
            final = up[up.index("You have now seen all"):]
            self.assertTrue(seq[0].startswith(task))
            self.assertTrue(seq[-1].endswith("\n\n" + final))
            text = (up + " ".join(seq)).lower()
            for word in ("efficien", "fewer", "scoring", "as soon as", "turns total"):
                self.assertNotIn(word, text)
            self.assertNotIn(t["callable"].lower(), text)


class Manifests(unittest.TestCase):
    def test_committed_manifests_rebuild_exactly(self):
        for name, m in build_manifests.build(CONFIG).items():
            self.assertEqual(m, load_json(HERE / "manifests" / f"{name}.json"))
            self.assertEqual(m["manifest_sha256"], manifest_hash(m))

    def test_balance_nesting_and_disjoint_pilot(self):
        ids = {n: {t["callable"] for t in m["targets"]} for n, m in MANIFESTS.items()}
        self.assertEqual({n: len(v) for n, v in ids.items()}, {"pilot": 5, "main_25": 25, "main_50": 50})
        self.assertFalse(ids["pilot"] & ids["main_50"])
        self.assertTrue(ids["main_25"] < ids["main_50"])
        for n, per in (("pilot", 1), ("main_25", 5), ("main_50", 10)):
            domains = [t["domain"] for t in MANIFESTS[n]["targets"]]
            self.assertEqual({d: domains.count(d) for d in domains}, dict.fromkeys(build_manifests.DOMAINS, per))

    def test_overlap_and_boolean_repetition_are_recorded(self):
        for t in MANIFESTS["main_50"]["targets"]:
            want = (4, 4, 0) if t["domain"] == "logic" else (10, 100, 90)
            a = t["audit"]
            self.assertEqual((a["evidence_unique_inputs"], a["evaluation_cases"], a["evaluation_cases_unseen"]), want)

    def test_example_rendering_matches_the_benchmark(self):
        try:
            from function_detective.utils import format_io_example
        except ModuleNotFoundError as exc:
            self.skipTest(f"benchmark dependency missing: {exc}")
        for m in MANIFESTS.values():
            for t in m["targets"]:
                for e in t["evidence"]:
                    self.assertEqual(prompts.format_example(e["args"], e["expected"]),
                                     format_io_example(e["args"], e["expected"]))

    def test_prompt_lists_exactly_the_sandbox_builtins(self):
        source = (REPO / "sandbox_runner" / "runner.py").read_text()
        block = source[source.index('"__builtins__"') + 14: source.index("exec(code")]
        names = set(re.findall(r'"([a-z]+)":', block)) - {"print"}
        self.assertEqual(names, set(prompts.AVAILABLE_BUILTINS.split()))


class Reasoning(unittest.TestCase):
    CODE = "def solution(x):\n    return x"

    def test_variants_differ_only_in_the_final_instruction(self):
        for n, m in MANIFESTS.items():
            for a, b in zip(m["targets"], REASONING[n]["targets"]):
                for key in a:
                    if key not in ("user_messages", "prompt_sha256"):
                        self.assertEqual(a[key], b[key], key)
                self.assertEqual(a["user_messages"]["sequential"][:9], b["user_messages"]["sequential"][:9])
                for arm in ("upfront", "sequential"):
                    x, y = a["user_messages"][arm][-1], b["user_messages"][arm][-1]
                    cut = "You have now seen all 10 examples. "
                    self.assertEqual(x.split(cut)[0], y.split(cut)[0])
                    self.assertEqual(x[x.index("SOLVE:"):], y[y.index("SOLVE:"):])
                    self.assertIn("REASONING:", y)

    def test_parsing(self):
        fence = f"```python\n{self.CODE}\n```"
        other = "```python\ndef solution(x):\n    return 0\n```"
        for text, trunc, status, strict, reasoning in [
            (f"REASONING:\nIt is identity.\nSOLVE:\n{fence}", False, "submitted", True, "It is identity."),
            (f"It is identity.\nSOLVE:\n{fence}", False, "submitted", False, "It is identity."),
            (f"SOLVE:\n{fence}", False, "submitted", False, None),
            (f"REASONING:\nTry {other}\nSOLVE:\n{fence}", False, "submitted", False, "Try"),
            (f"REASONING:\nA.\nSOLVE:\n{other}\nWait, no.\nSOLVE:\n{fence}", False, "submitted", False, "A."),
            ("REASONING:\nIt is", True, "truncated", False, "It is"),
        ]:
            got = parse_final(text, trunc, "reason_first")
            self.assertEqual((got["status"], got["strict"], got["reasoning"]), (status, strict, reasoning), text)
            self.assertEqual(got["code"], self.CODE if status == "submitted" else None)

    def test_run_analysis_and_trace(self):
        m = REASONING["pilot"]
        reply = lambda msgs, c: ("REASONING:\nMaybe it is constant.\n" + solve("def solution(*a):\n    return 0")
                                 if "SOLVE:" in msgs[-1]["content"] else "NEXT:")
        with tempfile.TemporaryDirectory() as d:
            run.run_manifest(m, d, CONFIG, ScriptedBackend(reply), TrustedLocalSandbox(), ENV, log=lambda *_: None)
            r, ledger = load_json(Path(d) / "run.json"), read_jsonl(Path(d) / "episodes.jsonl")
            s, pairs = analyze.summarise(r, m, ledger)
            self.assertEqual(s["arms"]["sequential"]["gave_reasoning"], 5)
            self.assertEqual(s["arms"]["upfront"]["protocol_clean"], 5)
            analyze.report(r, s, pairs)
            text = trace.build(r, m, ledger)
        self.assertEqual(text.count("Maybe it is constant."), 10)
        for e in ledger:
            self.assertIn(e["episode_id"], text)
        self.assertIn("Contradicted by", text)
        self.assertIn("Failed unseen cases", text)


class Parsing(unittest.TestCase):
    CODE = "def solution(x):\n    return x"

    def test_final(self):
        fence = f"```python\n{self.CODE}\n```"
        cases = [
            (f"SOLVE:\n{fence}", False, "submitted", True), (f"SOLVE: {fence}\n", False, "submitted", True),
            (f"Here it is.\nSOLVE:\n{fence}", False, "submitted", False), (fence, False, "submitted", False),
            (f"SOLVE:\n{self.CODE}", False, "submitted", False), (f"{fence}\n{fence}", False, "ambiguous", False),
            ("", False, "empty", False), ("I am not sure.", False, "no_code", False), ("NEXT:", False, "no_code", False),
            (f"SOLVE:\n```python\n{self.CODE}", True, "truncated", False),
        ]
        for text, trunc, status, strict in cases:
            got = parse_final(text, trunc)
            self.assertEqual((got["status"], got["strict"]), (status, strict), text)
            self.assertEqual(got["code"], self.CODE if status == "submitted" else None)

    def test_continuation(self):
        for text, trunc, kind in [("NEXT:", False, "ok"), (" next: ", False, "invalid"), ("`NEXT`", False, "ok"),
                                  ("", False, "empty"), ("SOLVE: x", False, "early_solve"),
                                  ("NEXT: I think it doubles", False, "invalid"), ("long", True, "truncated"),
                                  ("```python\ndef f(x):\n    return x", True, "early_solve")]:
            self.assertEqual(classify_continuation(text, trunc), kind, text)


class Scoring(unittest.TestCase):
    def test_correct_answers_pass_for_every_target(self):
        for t in MANIFESTS["main_50"]["targets"] + MANIFESTS["pilot"]["targets"]:
            fn = getattr(FUNCTIONS, t["callable"])
            self.assertEqual([canonical(fn(*c["args"])) for c in t["evaluation_cases"]],
                             [canonical(c["expected"]) for c in t["evaluation_cases"]])
            r = score(TrustedLocalSandbox(), truth_table_code(t), t["evaluation_cases"])
            self.assertEqual(r["verdict"], "pass", t["target_id"])

    def test_verdicts(self):
        cases = [{"args": [1], "expected": 2}, {"args": [5], "expected": 6}]
        for code, verdict in [("def solution(x):\n    return x + 1", "pass"), ("def solution(x):\n    return 2", "wrong_output"),
                              ("def solution(x):\n    return x / 0", "runtime_error"), ("def solution(x) return", "load_error"),
                              ("import os\ndef solution(x):\n    return 2", "load_error"),
                              ("def solution(x):\n    while True: pass", "timeout")]:
            self.assertEqual(score(TrustedLocalSandbox(2), code, cases)["verdict"], verdict, code)

    def test_compat_scorer_covers_known_runner_limits(self):
        cases = [{"args": [3], "expected": -3}]
        code = "def helper(x):\n    return x + 0\ndef solution(x):\n    return -helper(x) if isinstance(x, int) else 0"
        self.assertNotEqual(score(TrustedLocalSandbox(), code, cases)["verdict"], "pass")
        self.assertEqual(score(TrustedLocalSandbox(), code, cases, compat=True)["verdict"], "pass")

    def test_same_verdict_as_benchmark_validator(self):
        try:
            from function_detective import utils
        except ModuleNotFoundError as exc:
            self.skipTest(f"benchmark dependency missing: {exc}")
        t = MANIFESTS["pilot"]["targets"][1]
        real = subprocess.run
        def fake(cmd, **kw):
            return real(["python3", "-I", str(REPO / "sandbox_runner" / "runner.py")], **kw)
        for code in (truth_table_code(t), "def solution(x):\n    return x"):
            with mock.patch.object(utils, "get_sandbox_status", return_value=(True, "")), \
                    mock.patch.object(utils.subprocess, "run", side_effect=fake):
                ok, acc, _ = utils.validate_function_logic(code, t["evaluation_cases"])
            ours = score(TrustedLocalSandbox(), code, t["evaluation_cases"])
            self.assertEqual((ok, acc), (ours["verdict"] == "pass", sum(ours["passed"]) / len(ours["passed"])))

    def test_docker_command_is_isolated_and_failures_are_infrastructure(self):
        box, done = DockerSandbox("img"), lambda rc, out="": subprocess.CompletedProcess([], rc, out, "boom")
        with mock.patch("subprocess.run", return_value=done(0, "{}")) as m:
            box.execute("{}")
        cmd = " ".join(m.call_args[0][0])
        for flag in ("--network none", "--read-only", "--memory 512m", "--pids-limit 64", "--cap-drop ALL"):
            self.assertIn(flag, cmd)
        with mock.patch("subprocess.run", return_value=done(125)), self.assertRaises(SandboxInfrastructureError):
            box.execute("{}")
        with mock.patch.object(box, "execute", side_effect=subprocess.TimeoutExpired("docker", 1)), \
                self.assertRaises(SandboxInfrastructureError):
            score(box, "x", [{"args": [1], "expected": 1}])


class Failures(unittest.TestCase):
    def setUp(self):
        self.t = MANIFESTS["pilot"]["targets"][1]

    def test_model_failures_are_completed_and_keep_the_target(self):
        for reply, outcome in [("", "no_submission_empty"), ("dunno", "no_submission_no_code"),
                               (("SOLVE:\n```python\ndef solution(x):", "length"), "no_submission_truncated")]:
            ep, _, sandbox = play(self.t, "upfront", lambda m, c: reply)
            self.assertEqual((ep["status"], ep["outcome"], ep["success"], ep["target_id"]),
                             ("completed", outcome, False, self.t["target_id"]))
            self.assertEqual(sandbox.executed, [])

    def test_seen_example_that_refutes_the_code_is_reported(self):
        ep, _, _ = play(self.t, "upfront", lambda m, c: solve("def solution(x):\n    return x"))
        want = [i for i, e in enumerate(self.t["evidence"], 1) if e["args"][0] != e["expected"]]
        self.assertEqual(ep["scoring"]["evidence_items_refuting_code"], want)

    def test_backend_errors_are_retried_logged_and_never_count_as_model_failure(self):
        calls = []
        def flaky(m, c):
            calls.append(1)
            if len(calls) <= 2:
                raise BackendInfrastructureError("down")
            return perfect(self.t)(m, c)
        ep, _, _ = play(self.t, "upfront", flaky)
        self.assertTrue(ep["success"])
        self.assertEqual(len(ep["turns"][0]["infrastructure_errors"]), 2)
        def dead(m, c):
            if c["turn"] == 4:
                raise BackendInfrastructureError("down")
            return "NEXT:"
        ep, _, _ = play(self.t, "sequential", dead)
        self.assertEqual((ep["status"], ep["success"], ep["n_evidence_seen"]), ("infrastructure_incomplete", None, 3))


class EndToEnd(unittest.TestCase):
    def go(self, manifest, out, reply, sandbox=None):
        backend = ScriptedBackend(reply)
        run.run_manifest(manifest, out, CONFIG, backend, sandbox or TrustedLocalSandbox(), ENV,
                         log=lambda *_: None, sleep=lambda s: None)
        return backend

    def test_resume_analysis_and_infrastructure_exclusion(self):
        m = MANIFESTS["main_25"]
        by_id = {t["target_id"]: t for t in m["targets"]}
        lost = m["targets"][0]["target_id"]
        fails = {t["target_id"] for t in m["targets"][1:4]}
        broken = [True]
        def reply(messages, ctx):
            if ctx["target_id"] == lost and ctx["arm"] == "sequential" and broken[0]:
                raise BackendInfrastructureError("down")
            if ctx["target_id"] in fails and ctx["arm"] == "sequential" and ctx["turn"] == 10:
                return "no idea"
            return perfect(by_id[ctx["target_id"]])(messages, ctx)
        with tempfile.TemporaryDirectory() as d:
            self.go(m, d, reply)
            ledger = read_jsonl(Path(d) / "episodes.jsonl")
            self.assertEqual(len(ledger), 50)
            s, _ = analyze.summarise({}, m, ledger)
            self.assertEqual(s["eligible_pairs"], 24)
            self.assertEqual([i["target_id"] for i in s["incomplete_pairs"]], [lost])
            self.assertEqual((s["primary"]["both"], s["primary"]["upfront_only"]), (21, 3))
            self.assertAlmostEqual(s["primary"]["difference_upfront_minus_sequential"], 3 / 24)
            lo, hi = s["primary"]["bootstrap_95"]
            self.assertTrue(0 <= lo <= 3 / 24 <= hi)
            broken[0] = False
            backend = self.go(m, d, reply)  # resume replays only the lost episode
            self.assertEqual(len(backend.calls), 10)
            ledger = read_jsonl(Path(d) / "episodes.jsonl")
            self.assertEqual(len(ledger), 51)
            s, pairs = analyze.summarise({}, m, ledger)
            self.assertEqual(s["eligible_pairs"], 25)
            text = analyze.report(load_json(Path(d) / "run.json"), s, pairs)
            self.assertIn("Discordant", text)

    def test_changed_settings_cannot_be_mixed_into_a_run(self):
        m = MANIFESTS["pilot"]
        by_id = {t["target_id"]: t for t in m["targets"]}
        with tempfile.TemporaryDirectory() as d:
            self.go(m, d, lambda msg, c: perfect(by_id[c["target_id"]])(msg, c))
            s, pairs = analyze.summarise({}, m, read_jsonl(Path(d) / "episodes.jsonl"))
            self.assertNotIn("bootstrap_95", s["primary"])
            self.assertIn("Feasibility check only", analyze.report(load_json(Path(d) / "run.json"), s, pairs))
            changed = copy.deepcopy(CONFIG)
            changed["decoding"]["temperature"] = 1
            with self.assertRaises(SystemExit):
                run.run_manifest(m, d, changed, ScriptedBackend(lambda *_: ""), TrustedLocalSandbox(), ENV)

    def test_main_study_is_locked(self):
        with mock.patch("sys.argv", ["run.py", "run", "--manifest", "main_25", "--out", "/nonexistent/x"]), \
                self.assertRaises(SystemExit) as exc:
            run.main()
        self.assertIn("locked", str(exc.exception))


class Ollama(unittest.TestCase):
    def test_refuses_remote_endpoints(self):
        for url in ("https://api.openai.com", "http://ollama.com", "http://127.0.0.1.evil.com"):
            with self.assertRaises(ValueError):
                OllamaBackend(url, "x")

    def test_http_contract(self):
        seen = []
        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def reply(self, obj, code=200):
                self.send_response(code); self.end_headers(); self.wfile.write(json.dumps(obj).encode())
            def do_GET(self):
                self.reply({"/api/tags": {"models": [{"name": "m", "digest": "dae1", "size": 1}]},
                            "/api/version": {"version": "0"}, "/api/ps": {"models": []}}[self.path])
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                if self.path == "/api/show": return self.reply({"details": {}})
                seen.append(body)
                if len(seen) > 1: return self.reply({"error": "x"}, 500)
                self.reply({"done": True, "done_reason": "length", "message": {"content": "NEXT:"}, "eval_count": 2})
        server = http.server.HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close); self.addCleanup(server.shutdown)
        b = OllamaBackend(f"http://127.0.0.1:{server.server_port}", "m", 5)
        self.assertEqual(b.describe()["digest"], "dae1")
        r = b.chat([{"role": "user", "content": "hi"}], 7, CONFIG["decoding"])
        self.assertEqual((r["text"], r["finish_reason"], r["usage"]["eval_count"]), ("NEXT:", "length", 2))
        opts = seen[0]["options"]
        self.assertEqual((opts["num_predict"], opts["temperature"], opts["num_ctx"], opts["seed"]), (7, 0, 16384, 20261223))
        with self.assertRaises(BackendInfrastructureError):
            b.chat([], 7, CONFIG["decoding"])


class Ledger(unittest.TestCase):
    def test_unusual_line_separators_inside_strings(self):
        rows = [{"text": "a\x85b\u2028c\x1cd\x0c"}, {"text": "e"}]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "episodes.jsonl"
            p.write_text("".join(canonical(r) + "\n" for r in rows), encoding="utf-8")
            self.assertEqual(read_jsonl(p), rows)


if __name__ == "__main__":
    unittest.main()
