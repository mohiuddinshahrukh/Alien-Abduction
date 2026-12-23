#!/usr/bin/env python3
"""Run the matched-delivery experiment against a local Ollama model.

  python3 matched_delivery/run.py preflight
  python3 matched_delivery/run.py run --manifest pilot_reasoning --out matched_delivery/runs/pilot_reasoning
  python3 matched_delivery/run.py run --manifest main_50_reasoning --out ... --approve-main   # only after sign-off

Re-running the same command resumes: finished episodes are skipped, and an episode that was
interrupted by infrastructure gets one more attempt. Model output is never retried.
"""
import argparse
import datetime
import platform
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.backends import BackendInfrastructureError, OllamaBackend
from matched_delivery.common import (ARMS, HERE, REPO, canonical, load_json, manifest_hash, read_jsonl, sha256_file,
                                     sha256_obj, write_json)
from matched_delivery.parsing import classify_continuation, parse_final
from matched_delivery.sandbox import DockerSandbox, SandboxInfrastructureError, score


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def call_with_retries(backend, messages, max_tokens, config, context, sleep=time.sleep):
    """Retry infrastructure errors only. Every failed attempt is returned for logging."""
    policy, errors = config["retry_policy"], []
    for attempt in range(policy["infrastructure_request_retries"] + 1):
        try:
            return backend.chat(messages, max_tokens, config["decoding"], context), errors
        except BackendInfrastructureError as exc:
            errors.append({"attempt": attempt + 1, "at": now(), "error": str(exc)})
            if attempt < policy["infrastructure_request_retries"]:
                sleep(policy["retry_wait_s"])
    return None, errors


def run_episode(target, arm, backend, sandbox, config, sleep=time.sleep):
    """Play one arm for one target. Returns a complete record, whatever goes wrong."""
    user_messages, dec = target["user_messages"][arm], config["decoding"]
    n_items, n_turns = len(target["evidence"]), len(user_messages)
    history, turns, seen = [], [], []
    ep = {"target_id": target["target_id"], "domain": target["domain"], "arm": arm, "started_at": now(),
          "status": None, "outcome": None, "success": None}
    start = time.monotonic()

    def finish(status, outcome, **extra):
        ep.update(status=status, outcome=outcome, finished_at=now(), wall_s=round(time.monotonic() - start, 3),
                  evidence_seen=seen, n_evidence_seen=len(seen), turns=turns, **extra)
        return ep

    for t, message in enumerate(user_messages, 1):
        final = t == n_turns
        limit = dec["max_tokens_final"] if final else dec["max_tokens_continue"]
        history.append({"role": "user", "content": message})
        # A token is at least one UTF-8 byte, so this bound rules out silent context truncation.
        size_bound = sum(len(m["content"].encode()) + 16 for m in history) + limit
        reply, errors = call_with_retries(backend, history, limit, config,
                                          {"target_id": target["target_id"], "arm": arm, "turn": t}, sleep)
        turn = {"turn": t, "final": final, "user": message, "max_tokens": limit, "infrastructure_errors": errors,
                "context_overflow_possible": size_bound > dec["num_ctx"]}
        turns.append(turn)
        if reply is None:
            turn["kind"] = "no_response"
            return finish("infrastructure_incomplete", "model_backend_failure")
        # Log evidence only once the model has actually answered a message containing it.
        new = range(1, n_items + 1) if arm == "upfront" else [t]
        seen.extend({"turn": t, "item": i, **target["evidence"][i - 1]} for i in new)
        truncated = reply["finish_reason"] == "length"
        turn.update(assistant=reply["text"], finish_reason=reply["finish_reason"], truncated=truncated,
                    wall_s=round(reply["wall_s"], 3), usage=reply["usage"])
        history.append({"role": "assistant", "content": reply["text"]})
        if not final:
            turn["kind"] = classify_continuation(reply["text"], truncated)

    parsed = parse_final(reply["text"], truncated, target.get("answer_style", "code_only"))
    turn["kind"] = "final_" + parsed["status"]
    violations = [{"turn": x["turn"], "kind": x["kind"]} for x in turns[:-1] if x["kind"] != "ok"]
    common = {"submission": parsed, "continuation_violations": violations,
              "protocol_clean": parsed["status"] == "submitted" and parsed["strict"] and not violations}
    if parsed["status"] != "submitted":
        return finish("completed", "no_submission_" + parsed["status"], **{**common, "success": False})

    cases, in_ev = target["evaluation_cases"], target["case_in_evidence"]
    try:
        primary = score(sandbox, parsed["code"], cases)
        compat = score(sandbox, parsed["code"], cases, compat=True)
    except SandboxInfrastructureError as exc:
        return finish("infrastructure_incomplete", "sandbox_failure", infrastructure_error=str(exc), **common)
    by_input = {canonical(c["args"]): p for c, p in zip(cases, primary["passed"])}
    refuted = [i for i, e in enumerate(target["evidence"], 1) if not by_input[canonical(e["args"])]]
    unseen = [p for p, s in zip(primary["passed"], in_ev) if not s]
    scoring = {
        "verdict": primary["verdict"], "error": primary["error"], "outputs": primary["outputs"],
        "passed": primary["passed"], "n_cases": len(cases), "n_passed": sum(primary["passed"]),
        "n_unseen": len(unseen), "n_unseen_passed": sum(unseen),
        "evidence_items_refuting_code": refuted,
        "compat_verdict": compat["verdict"], "compat_n_passed": sum(compat["passed"]),
    }
    return finish("completed", primary["verdict"], **{**common, "success": primary["verdict"] == "pass"},
                  scoring=scoring)


def shell(*cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return r.stdout.strip() if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def host_info():
    info = {"platform": platform.platform(), "machine": platform.machine(), "python": platform.python_version()}
    for key in ("machdep.cpu.brand_string", "hw.memsize", "hw.model", "vm.swapusage"):
        value = shell("sysctl", "-n", key)
        if value:
            info[key] = value
    return info


def code_state():
    files = sorted(HERE.glob("*.py")) + [HERE / "config.json", REPO / "sandbox_runner" / "runner.py"]
    return {"git_commit": shell("git", "-C", str(REPO), "rev-parse", "HEAD"),
            "git_dirty": bool(shell("git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no")),
            "code_sha256": sha256_obj({f.name: sha256_file(f) for f in files})}


def load_manifest(name):
    m = load_json(HERE / "manifests" / f"{name}.json")
    if m["manifest_sha256"] != manifest_hash(m):
        sys.exit(f"manifest {name} was modified after freezing")
    return m


def preflight(config, backend, sandbox):
    model = backend.describe()
    prefix = config["model"]["expected_digest_prefix"]
    if model["digest"] is not None and not model["digest"].replace("sha256:", "").startswith(prefix):
        sys.exit(f"model digest {model['digest']} does not start with the pinned {prefix}")
    image = sandbox.image_id()
    if not sandbox.health():
        sys.exit("sandbox health check failed")
    return {"model": model, "sandbox_image_id": image, "host": host_info(), **code_state()}


def run_manifest(manifest, out, config, backend, sandbox, env, log=print, sleep=time.sleep):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    ledger = out / "episodes.jsonl"
    # Anything that could change behaviour between two halves of a run is part of the identity.
    identity = {"manifest_sha256": manifest["manifest_sha256"], "config": config, "code_sha256": env["code_sha256"],
                "model_digest": env["model"]["digest"], "ollama_version": env["model"].get("ollama_version"),
                "sandbox_image_id": env["sandbox_image_id"]}
    run_file = out / "run.json"
    run = load_json(run_file) if run_file.exists() else {"manifest": manifest["name"], "role": manifest["role"],
                                                         "identity": identity, "sessions": []}
    if run["identity"] != identity:
        sys.exit("this output folder belongs to a run with different settings, code or model; use a new --out")
    session = {"started_at": now(), "environment": env}
    run["sessions"].append(session)
    write_json(run_file, run)

    previous = read_jsonl(ledger)
    total, done = len(manifest["targets"]) * 2, 0
    for target in manifest["targets"]:
        first = target["first_arm"]
        for arm in (first, [a for a in ARMS if a != first][0]):
            done += 1
            past = [e for e in previous if (e["target_id"], e["arm"]) == (target["target_id"], arm)]
            if any(e["status"] == "completed" for e in past):
                continue
            if len(past) >= config["retry_policy"]["max_episode_attempts"]:
                log(f"[{done}/{total}] {target['target_id']} {arm}: attempts used up, left incomplete")
                continue
            try:
                ep = run_episode(target, arm, backend, sandbox, config, sleep)
            except Exception as exc:  # a harness bug must not lose the target id
                ep = {"target_id": target["target_id"], "domain": target["domain"], "arm": arm, "started_at": now(),
                      "status": "infrastructure_incomplete", "outcome": "harness_error", "success": None,
                      "infrastructure_error": f"{type(exc).__name__}: {exc}", "turns": []}
            ep["attempt"] = len(past) + 1
            ep["episode_id"] = f"{manifest['name']}:{target['target_id']}:{arm}:{ep['attempt']}"
            try:
                ep["model_memory"] = [{k: m.get(k) for k in ("name", "size", "size_vram", "context_length")}
                                      for m in backend.loaded()]
            except BackendInfrastructureError:
                ep["model_memory"] = None
            ep["swap"] = shell("sysctl", "-n", "vm.swapusage")
            with ledger.open("a", encoding="utf-8") as fh:
                fh.write(canonical(ep) + "\n")
            log(f"[{done}/{total}] {target['target_id']} {arm}: {ep['status']} / {ep['outcome']} ({ep.get('wall_s', 0)} s)")
    session["finished_at"] = now()
    write_json(run_file, run)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("preflight", help="check model, digest and sandbox without generating anything")
    r = sub.add_parser("run")
    r.add_argument("--manifest", required=True, choices=[s + v for v in ("_reasoning", "") for s in ("pilot", "main_25", "main_50")])
    r.add_argument("--out", required=True)
    r.add_argument("--approve-main", action="store_true", help="required for main_* manifests")
    args = ap.parse_args()
    config = load_json(HERE / "config.json")
    manifest = load_manifest(args.manifest) if args.cmd == "run" else None
    if manifest and manifest["role"] == "main" and not args.approve_main:
        sys.exit("Main study is locked. Review the pilot report first, then add --approve-main.")
    backend = OllamaBackend(config["model"]["base_url"], config["model"]["tag"],
                            config["retry_policy"]["request_timeout_s"])
    sandbox = DockerSandbox(config["sandbox"]["image"], config["sandbox"]["timeout_s"])
    try:
        env = preflight(config, backend, sandbox)
    except (BackendInfrastructureError, SandboxInfrastructureError) as exc:
        sys.exit(f"preflight failed: {exc}")
    print(f"preflight ok: {env['model']['tag']} {env['model']['digest'][:12]} | Ollama {env['model']['ollama_version']}"
          f" | sandbox {env['sandbox_image_id'][:19]}")
    if manifest:
        run_manifest(manifest, args.out, config, backend, sandbox, env)
        print(f"next: python3 matched_delivery/analyze.py {args.out} && python3 matched_delivery/trace.py {args.out}")


if __name__ == "__main__":
    main()
