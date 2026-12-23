#!/usr/bin/env python3
"""Build the frozen manifests from recorded instance files. No model is involved.

  pilot.json    5 targets, one per domain, from the older 25-target pool (disjoint from the paper's 50)
  main_25.json  proposed main sample: 5 per domain from the paper's 50 targets
  main_50.json  optional: all 50. main_25 is a strict subset.
  *_reasoning   same targets, evidence, tests and run order; only the final-answer instruction differs

Usage: python3 matched_delivery/build_manifests.py [--check]
--check rebuilds in memory and fails if a committed manifest differs.
"""
import argparse
import importlib.util
import inspect
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.common import (HERE, REPO, canonical, load_json, manifest_hash, sha256_file, sha256_obj,
                                     sha256_text, write_json)
from matched_delivery.prompts import build_user_messages

DOMAINS = ("numbers", "two_numbers", "string", "list", "logic")
IN = REPO / "function_detective" / "in"
PILOT_SOURCE = IN / "instance_passive_examples_oneshot.json"
MAIN_SOURCE = IN / "instances.json"
FUNCTIONS = REPO / "function_detective" / "functions.py"


def load_functions():
    spec = importlib.util.spec_from_file_location("_fd_functions", FUNCTIONS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_pool(path):
    """domain -> [(experiment, instance)] for the recorded one-shot exact-example mode."""
    pool = {}
    for exp in load_json(path)["experiments"]:
        if exp["mode"] == "passive_examples_oneshot":
            domain = exp["name"][: -len("_passive_examples_oneshot")]
            pool[domain] = [(exp["name"], g) for g in exp["game_instances"]]
    assert set(pool) == set(DOMAINS), sorted(pool)
    return pool


def build_target(functions, domain, exp_name, inst, source_name, n_items, first_arm, style):
    fn = getattr(functions, inst["callable"])
    cases = [{"args": c["args"], "expected": c["expected"]} for c in inst["test_cases"]]
    evidence = [{"args": e["args"], "expected": e["expected"]} for e in inst["passive_examples"][:n_items]]
    if len(evidence) != n_items:
        raise ValueError(f"{inst['callable']}: fewer than {n_items} recorded items")
    # The recorded outputs must match the current trusted function.
    for c in cases + evidence:
        if canonical(fn(*c["args"])) != canonical(c["expected"]):
            raise ValueError(f"{inst['callable']}: recorded output differs from functions.py for {c['args']}")
    seen = {canonical(e["args"]) for e in evidence}
    in_evidence = [canonical(c["args"]) in seen for c in cases]
    messages = build_user_messages(inst["signature"], evidence, style)
    return {
        **({} if style == "code_only" else {"answer_style": style}),
        "target_id": f"{domain}/{inst['callable']}",
        "domain": domain, "callable": inst["callable"], "signature": inst["signature"],
        "source_file": source_name, "source_experiment": exp_name, "source_game_id": inst["game_id"],
        "function_source_sha256": sha256_text(inspect.getsource(fn)),
        "first_arm": first_arm,
        "evidence": evidence, "evaluation_cases": cases, "case_in_evidence": in_evidence,
        "audit": {
            "evidence_items": len(evidence), "evidence_unique_inputs": len(seen),
            "evidence_unique_outputs": len({canonical(e["expected"]) for e in evidence}),
            "evaluation_cases": len(cases), "evaluation_unique_inputs": len({canonical(c["args"]) for c in cases}),
            "evaluation_cases_seen_in_evidence": sum(in_evidence),
            "evaluation_cases_unseen": len(cases) - sum(in_evidence),
        },
        "evidence_sha256": sha256_obj(evidence), "evaluation_sha256": sha256_obj(cases),
        "user_messages": messages,
        "prompt_sha256": {arm: sha256_obj(m) for arm, m in messages.items()},
    }


def build(config):
    functions, n, seed = load_functions(), config["n_items"], config["selection_seed"]
    pilot_pool, main_pool = load_pool(PILOT_SOURCE), load_pool(MAIN_SOURCE)
    names = lambda pool: {g["callable"] for v in pool.values() for _, g in v}
    assert not names(pilot_pool) & names(main_pool), "pilot pool overlaps the main pool"

    def make(name, picks, source, role, style="code_only"):
        order = [(d, e, g) for d in DOMAINS for e, g in picks[d]]
        rng = random.Random(f"{seed}:{name}:order")
        rng.shuffle(order)
        # Counterbalance which arm runs first across the shuffled run order.
        arms = ["upfront", "sequential"]
        rng.shuffle(arms)
        targets = [build_target(functions, d, e, g, source.name, n, arms[i % 2], style) for i, (d, e, g) in enumerate(order)]
        reasoning = style == "reason_first"
        m = {
            "name": name + ("_reasoning" if reasoning else ""), "role": role,
            "protocol_version": "1.1-reasoning" if reasoning else config["protocol_version"],
            **({"answer_style": style} if reasoning else {}),
            "n_items": n, "selection_seed": seed,
            "source_sha256": {source.name: sha256_file(source), "functions.py": sha256_file(FUNCTIONS)},
            "targets": targets,
        }
        m["manifest_sha256"] = manifest_hash(m)
        return m

    pilot, ranked = {}, {}
    for d in DOMAINS:
        pilot[d] = [random.Random(f"{seed}:pilot:{d}").choice(pilot_pool[d])]
        ranked[d] = list(main_pool[d])
        random.Random(f"{seed}:main:{d}").shuffle(ranked[d])
    samples = [("pilot", pilot, PILOT_SOURCE, "pilot"),
               ("main_25", {d: v[:5] for d, v in ranked.items()}, MAIN_SOURCE, "main"),
               ("main_50", ranked, MAIN_SOURCE, "main")]
    built = [make(*sample, style) for style in ("code_only", "reason_first") for sample in samples]
    return {m["name"]: m for m in built}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    for name, manifest in build(load_json(HERE / "config.json")).items():
        path = HERE / "manifests" / f"{name}.json"
        if args.check:
            if not path.exists() or load_json(path) != manifest:
                sys.exit(f"MISMATCH: {path}")
            print(f"ok  {name}: {len(manifest['targets'])} targets {manifest['manifest_sha256'][:12]}")
        else:
            write_json(path, manifest)
            print(f"wrote {path.relative_to(REPO)}: {len(manifest['targets'])} targets {manifest['manifest_sha256'][:12]}")


if __name__ == "__main__":
    main()
