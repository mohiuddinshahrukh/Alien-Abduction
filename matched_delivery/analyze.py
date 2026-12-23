#!/usr/bin/env python3
"""Summarise one run folder: writes summary.json, pairs.csv and report.md beside episodes.jsonl.

Primary outcome: a submitted solution passes every designated evaluation case. Failure to
submit counts as failure. Pairs with an infrastructure-incomplete arm are excluded from the
paired difference and listed by name. For the pilot no effect or interval is reported.
"""
import argparse
import collections
import csv
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.common import ARMS, HERE, load_json, manifest_hash, read_jsonl, write_json

BOOTSTRAP_N, BOOTSTRAP_SEED = 10_000, 20261223


def latest_episodes(ledger):
    """Completed attempt if there is one, else the last attempt."""
    best = {}
    for e in ledger:
        key = (e["target_id"], e["arm"])
        if key not in best or best[key]["status"] != "completed":
            best[key] = e
    return best


def bootstrap_ci(diffs_by_domain, n=BOOTSTRAP_N, seed=BOOTSTRAP_SEED):
    """95% percentile interval; resamples targets (pairs) within each domain."""
    rng, groups = random.Random(seed), [d for d in diffs_by_domain.values() if d]
    total = sum(map(len, groups))
    means = sorted(sum(sum(rng.choices(g, k=len(g))) for g in groups) / total for _ in range(n))
    return [means[int(0.025 * n)], means[int(0.975 * n) - 1]]


def paired(pairs, value):
    c = collections.Counter()
    for p in pairs:
        u, s = value(p["upfront"]), value(p["sequential"])
        c["both" if u and s else "upfront_only" if u else "sequential_only" if s else "neither"] += 1
    n = len(pairs)
    out = {"n_pairs": n, **{k: c[k] for k in ("both", "upfront_only", "sequential_only", "neither")}}
    if n:
        out["upfront_rate"] = (c["both"] + c["upfront_only"]) / n
        out["sequential_rate"] = (c["both"] + c["sequential_only"]) / n
        out["difference_upfront_minus_sequential"] = (c["upfront_only"] - c["sequential_only"]) / n
    return out


def compat_ok(e):
    return e.get("scoring", {}).get("compat_verdict") == "pass"


def unseen_ok(e):
    s = e.get("scoring")
    return bool(s) and s["n_unseen_passed"] == s["n_unseen"]


def summarise(run, manifest, ledger):
    latest = latest_episodes(ledger)
    pairs, incomplete = [], []
    for t in manifest["targets"]:
        eps = {a: latest.get((t["target_id"], a)) for a in ARMS}
        row = {"target_id": t["target_id"], "domain": t["domain"], "audit": t["audit"], **eps}
        if all(e and e["status"] == "completed" for e in eps.values()):
            pairs.append(row)
        else:
            incomplete.append({"target_id": t["target_id"],
                               **{a: (e or {}).get("outcome", "not_run") for a, e in eps.items()}})
    success = lambda e: bool(e["success"])
    by_domain = collections.defaultdict(list)
    for p in pairs:
        by_domain[p["domain"]].append(p)
    done = [p[a] for p in pairs for a in ARMS]
    turns = [t for e in ledger for t in e["turns"] if t.get("usage")]
    rate = lambda count, dur: (sum(t["usage"].get(count) or 0 for t in turns) * 1e9
                               / max(1, sum(t["usage"].get(dur) or 0 for t in turns)))
    arm_stats = {}
    for a in ARMS:
        es = [p[a] for p in pairs]
        arm_stats[a] = {
            "episodes": len(es), "outcomes": dict(collections.Counter(e["outcome"] for e in es)),
            "submitted": sum(e["submission"]["status"] == "submitted" for e in es),
            "submitted_strict_format": sum(e["submission"]["strict"] for e in es),
            "protocol_clean": sum(e["protocol_clean"] for e in es),
            "continuation_kinds": dict(collections.Counter(t["kind"] for e in es for t in e["turns"] if not t["final"])),
            "all_items_seen": sum(e["n_evidence_seen"] == manifest["n_items"] for e in es),
            "code_refuted_by_seen_example": sum(bool(e.get("scoring", {}).get("evidence_items_refuting_code")) for e in es),
            "mean_case_agreement": statistics.fmean([e["scoring"]["n_passed"] / e["scoring"]["n_cases"] if "scoring" in e
                                                     else 0.0 for e in es]) if es else None,
            **({"gave_reasoning": sum(bool(e["submission"]["reasoning"]) for e in es),
                "mean_reasoning_words": round(statistics.fmean([len((e["submission"]["reasoning"] or "").split()) for e in es]), 1)
                if es else None} if manifest.get("answer_style") == "reason_first" else {}),
            "median_episode_s": statistics.median([e["wall_s"] for e in es]) if es else None,
        }
    summary = {
        "manifest": manifest["name"], "role": manifest["role"], "targets": len(manifest["targets"]),
        "eligible_pairs": len(pairs), "incomplete_pairs": incomplete,
        "primary": paired(pairs, success),
        "by_domain": {d: paired(v, success) for d, v in sorted(by_domain.items())},
        "sensitivity": {
            "protocol_clean_pairs_only": paired([p for p in pairs if all(p[a]["protocol_clean"] for a in ARMS)], success),
            "strict_format_required": paired(pairs, lambda e: e["success"] and e["submission"]["strict"]),
            "compat_scorer": paired(pairs, compat_ok),
            "unseen_cases_only_excluding_boolean": paired([p for p in pairs if p["audit"]["evaluation_cases_unseen"]], unseen_ok),
        },
        "arms": arm_stats,
        "feasibility": {
            "episodes_in_ledger": len(ledger), "model_responses": len(turns),
            "infrastructure_errors": sum(len(t["infrastructure_errors"]) for e in ledger for t in e["turns"]),
            "truncated_responses": sum(bool(t.get("truncated")) for t in turns),
            "context_overflow_possible": sum(t["context_overflow_possible"] for e in ledger for t in e["turns"]),
            "generation_tokens_per_s": rate("eval_count", "eval_duration"),
            "prompt_tokens_per_s": rate("prompt_eval_count", "prompt_eval_duration"),
            "total_episode_s": sum(e.get("wall_s", 0) for e in ledger),
            "peak_model_bytes": max([m.get("size") or 0 for e in ledger for m in (e.get("model_memory") or [])], default=0),
            "swap_last": ledger[-1].get("swap") if ledger else None,
        },
        "discordant": [{"target_id": p["target_id"], "winner": "upfront" if success(p["upfront"]) else "sequential",
                        "upfront_episode": p["upfront"]["episode_id"], "sequential_episode": p["sequential"]["episode_id"]}
                       for p in pairs if success(p["upfront"]) != success(p["sequential"])],
    }
    if manifest["role"] == "main" and pairs:
        summary["primary"]["bootstrap_95"] = bootstrap_ci(
            {d: [int(success(p["upfront"])) - int(success(p["sequential"])) for p in v] for d, v in by_domain.items()})
    if done:
        per_pair = summary["feasibility"]["total_episode_s"] / len(pairs)
        summary["feasibility"]["projected_minutes"] = {"25_pairs": per_pair * 25 / 60, "50_pairs": per_pair * 50 / 60}
    return summary, pairs


def pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header),
            *["| " + " | ".join(map(str, r)) + " |" for r in rows], ""]


def report(run, s, pairs):
    pilot, f = s["role"] == "pilot", s["feasibility"]
    env = run["sessions"][-1]["environment"]
    L = [f"# {'Pilot' if pilot else 'Main'} report: {s['manifest']}", ""]
    if pilot:
        L += ["**Feasibility check only.** Five excluded, easier targets; nothing here is evidence about delivery effects.", ""]
    L += [f"- Model: `{env['model']['tag']}`, digest `{env['model']['digest']}`, Ollama {env['model'].get('ollama_version')}",
          f"- Commit `{env['git_commit']}` (uncommitted changes: {env['git_dirty']}); manifest `{run['identity']['manifest_sha256'][:16]}`",
          f"- Eligible pairs: {s['eligible_pairs']} of {s['targets']}", ""]
    if s["incomplete_pairs"]:
        L += ["## Incomplete pairs (excluded from paired results)", ""]
        L += table(["Target", *ARMS], [[i["target_id"], i["upfront"], i["sequential"]] for i in s["incomplete_pairs"]])
    L += ["## Feasibility", ""]
    L += table(["Measure", "Value"], [
        ["Model responses", f["model_responses"]], ["Generation speed", f"{f['generation_tokens_per_s']:.1f} tokens/s"],
        ["Prompt speed (counts cached tokens)", f"{f['prompt_tokens_per_s']:.0f} tokens/s"], ["Total episode time", f"{f['total_episode_s'] / 60:.1f} min"],
        *([["Projected 25 pairs", f"{f['projected_minutes']['25_pairs']:.0f} min"],
           ["Projected 50 pairs", f"{f['projected_minutes']['50_pairs']:.0f} min"]] if "projected_minutes" in f else []),
        ["Peak model memory", f"{f['peak_model_bytes'] / 1e9:.1f} GB"], ["Swap after last episode", f["swap_last"]],
        ["Truncated responses", f["truncated_responses"]], ["Turns where context could overflow", f["context_overflow_possible"]],
        ["Infrastructure errors", f["infrastructure_errors"]]])
    L += ["## Protocol compliance", ""]
    L += table(["Measure", *ARMS], [[k.replace("_", " "), *[s["arms"][a][k] if k != "mean_case_agreement" else pct(s["arms"][a][k])
                                                             for a in ARMS]] for k in s["arms"]["upfront"]])
    L += ["## Outcomes" + (" (scorer check, not an efficacy result)" if pilot else ""), ""]
    L += table(["Target", "Unique inputs", "Unseen cases", *ARMS],
               [[p["target_id"], p["audit"]["evidence_unique_inputs"], p["audit"]["evaluation_cases_unseen"],
                 p["upfront"]["outcome"], p["sequential"]["outcome"]] for p in pairs])
    if not pilot and pairs:
        pr = s["primary"]
        L += ["## Primary result", "",
              f"Upfront {pct(pr['upfront_rate'])}, sequential {pct(pr['sequential_rate'])}; difference "
              f"{100 * pr['difference_upfront_minus_sequential']:+.1f} points, 95% domain-stratified target bootstrap "
              f"[{100 * pr['bootstrap_95'][0]:+.1f}, {100 * pr['bootstrap_95'][1]:+.1f}]. One model, one greedy run per arm, "
              "small sample: descriptive, not a significance claim.", ""]
        cols = ["n_pairs", "both", "upfront_only", "sequential_only", "neither"]
        rows = [["All", *[pr[c] for c in cols]]] + [[d, *[v[c] for c in cols]] for d, v in s["by_domain"].items()]
        rows += [[k.replace("_", " "), *[v[c] for c in cols]] for k, v in s["sensitivity"].items()]
        L += table(["Set", "Pairs", "Both", "Upfront only", "Sequential only", "Neither"], rows)
        L += ["## Discordant pairs", ""]
        for p in pairs:
            if p["upfront"]["success"] == p["sequential"]["success"]:
                continue
            L += [f"### {p['target_id']}", ""]
            for a in ARMS:
                e = p[a]
                sc = e.get("scoring", {})
                L += [f"**{a}** `{e['episode_id']}`: {e['outcome']}, {sc.get('n_passed', 0)}/{sc.get('n_cases', '-')} cases; "
                      f"contradicted by seen examples: {sc.get('evidence_items_refuting_code') or 'none'}", "",
                      "```python", e["submission"]["code"] or "(no code submitted)", "```", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    out = Path(ap.parse_args().run_dir)
    run = load_json(out / "run.json")
    manifest = load_json(HERE / "manifests" / f"{run['manifest']}.json")
    if manifest_hash(manifest) != run["identity"]["manifest_sha256"]:
        sys.exit("manifest no longer matches the one used for this run")
    summary, pairs = summarise(run, manifest, read_jsonl(out / "episodes.jsonl"))
    write_json(out / "summary.json", summary)
    with (out / "pairs.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["target_id", "domain", "evidence_unique_inputs", "cases_unseen", "upfront_outcome", "sequential_outcome",
                    "upfront_success", "sequential_success", "upfront_episode", "sequential_episode"])
        for p in pairs:
            w.writerow([p["target_id"], p["domain"], p["audit"]["evidence_unique_inputs"], p["audit"]["evaluation_cases_unseen"],
                        *[p[a]["outcome"] for a in ARMS], *[int(p[a]["success"]) for a in ARMS],
                        *[p[a]["episode_id"] for a in ARMS]])
    text = report(run, summary, pairs)
    (out / "report.md").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
