#!/usr/bin/env python3
"""Read-only audit of the recorded original runs. Writes only to --out.

  python3 matched_delivery/audit_recorded_runs.py --out matched_delivery/docs/recorded_run_audit.json
  ... --rescore docker     also re-score one-shot answers that the original parser rejected

Re-scoring executes recorded model code, so it needs the Docker sandbox. (`--rescore disposable`
runs a plain subprocess and is only acceptable inside a throwaway container.)
"""
import argparse
import ast
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.common import HERE, REPO, canonical, load_json, write_json


def clean(text):
    """The clean-up steps of FunctionDetective._parse_response."""
    s = re.sub(r"```json(.*?)```", r"\1", text.strip(), flags=re.DOTALL).strip()
    s = re.sub(r"```(.*?)```", r"\1", s, flags=re.DOTALL).strip()
    return re.sub("```", "", s).strip()


def is_json(text):
    try:
        json.loads(clean(text))
        return True
    except ValueError:
        return False


def python_dict(text):
    """The single-quoted dict that the prompt's own format example shows."""
    try:
        v = ast.literal_eval(clean(text))
        return v if isinstance(v, dict) else None
    except (ValueError, SyntaxError, MemoryError, RecursionError):
        return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rescore", choices=["docker", "disposable"])
    args = ap.parse_args()
    sandbox = None
    if args.rescore == "docker":
        from matched_delivery.sandbox import DockerSandbox
        sandbox = DockerSandbox("functionigma-sandbox")
        sandbox.image_id()
    elif args.rescore:
        from matched_delivery.tests.local_sandbox import TrustedLocalSandbox
        sandbox = TrustedLocalSandbox()
    from matched_delivery.sandbox import score

    cells = collections.defaultdict(collections.Counter)
    for folder in sorted((REPO / "results").glob("*/function_detective/*/*/")):
        model, experiment = folder.parts[-4], folder.parts[-2]
        mode = next(m for m in ("active_inputs", "active_pair_checks", "passive_examples_oneshot", "passive_labeled_pairs_oneshot",
                                "passive_examples", "passive_labeled_pairs") if experiment.endswith(m))
        c = cells[f"{model} | {mode}"]
        c["instance_folders"] += 1
        if not (folder / "interactions.json").exists():
            c["no_interactions_file"] += 1
            continue
        d, inst = load_json(folder / "interactions.json"), load_json(folder / "instance.json")
        c["episodes"] += 1
        c["success"] += bool(d["Success"])
        c["aborted"] += bool(d["Aborted"])
        events = [e for t in d["turns"] for e in t]
        replies = [str(e["action"].get("content")) for e in events if e["from"] != "GM"]
        c["replies"] += len(replies)
        c["parse_errors"] += d["parse_error_count"]
        c["ended_without_scored_submission"] += not any(e["action"]["type"] == "submitted_solution" for e in events)
        tests = {canonical(t["args"]) for t in inst["test_cases"]}
        seen = {canonical(p["args"]) for p in d["observed_pairs"]}
        c["observed_inputs"] += len(seen)
        c["observed_inputs_also_in_tests"] += len(seen & tests)
        prompt = events[0]["action"]["content"]
        c["unshown_seed_pair_counted_as_observed"] += (
            mode.startswith("active") and any(p.get("round") == 0 for p in d["observed_pairs"]) and "Preloaded examples" not in prompt)
        if mode == "passive_examples_oneshot":
            c[f"prompt_items_{len(re.findall(r'^[0-9]+[.] ', prompt, re.M))}"] += 1
        if mode.endswith("_oneshot") and replies and not is_json(replies[0]):
            v = python_dict(replies[0])
            c["rejected_replies"] += 1
            c["rejected_but_valid_python_dict"] += v is not None
            if v is not None and sandbox:
                c["rejected_but_correct_when_read"] += score(sandbox, str(v.get("hypothesis")), inst["test_cases"])["verdict"] == "pass"
    out = {"source": "results/ at the branch point (0caaf80f)", "rescored": args.rescore,
           "cells": {k: dict(sorted(v.items())) for k, v in sorted(cells.items())}}
    write_json(args.out, out)
    cols = ["instance_folders", "episodes", "success", "parse_errors", "ended_without_scored_submission",
            "rejected_but_valid_python_dict", "rejected_but_correct_when_read", "unshown_seed_pair_counted_as_observed"]
    print("model | mode | " + " | ".join(cols))
    for k, v in out["cells"].items():
        print(k, "|", " | ".join(str(v.get(c, 0)) for c in cols), "|", {a: b for a, b in v.items() if a.startswith("prompt_items")})


if __name__ == "__main__":
    main()
