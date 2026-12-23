#!/usr/bin/env python3
"""Write traces.md: for every target, what the model saw, wrote and submitted, and which cases decided the result.

  python3 matched_delivery/trace.py matched_delivery/runs/pilot_reasoning

Everything is copied from the ledger, the frozen manifest and functions.py; nothing is interpreted.
The model's written reasoning is what it said, not proof of how it reached its answer.
"""
import argparse
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.analyze import latest_episodes
from matched_delivery.build_manifests import load_functions
from matched_delivery.common import ARMS, HERE, canonical, load_json, manifest_hash, read_jsonl
from matched_delivery.prompts import format_example, format_value

MAX_FAILURES = 5


def fenced(text, language=""):
    fence = "```"
    while fence in text:
        fence += "`"
    return [fence + language, text, fence, ""]


def shown(outputs, i):
    if outputs is None:
        return "no output"
    return "error" if outputs[i] == "__ERROR__" else format_value(outputs[i])


def failure_table(rows):
    return ["| Input | Expected | Model's code returned |", "|---|---|---|",
            *["| " + " | ".join("`" + c.replace("|", "\\|") + "`" for c in r) + " |" for r in rows], ""]


def trace_arm(target, episode, line):
    arm = episode["arm"]
    L = [f"### {arm.capitalize()}: {episode['outcome']}", "",
         f"Source: `episodes.jsonl` line {line}, `{episode['episode_id']}`", ""]
    if episode["status"] != "completed":
        return L + ["Not completed because of infrastructure; no model result.", ""]
    bad = episode["continuation_violations"]
    if arm == "sequential":
        L += ["Intermediate turns: " + ("all `NEXT:`" if not bad else
              ", ".join(f"turn {b['turn']} was {b['kind']}" for b in bad)), ""]
    sub = episode["submission"]
    if "reasoning" in sub:
        L += ["**Model's written reasoning**", "", *(fenced(sub["reasoning"], "text") if sub["reasoning"] else ["(none)", ""])]
    if sub["code"] is None:
        return L + ["**No usable submission.** Full final reply:", "", *fenced(episode["turns"][-1]["assistant"] or "(empty)", "text")]
    L += ["**Submitted code**", "", *fenced(sub["code"], "python")]
    sc, cases = episode["scoring"], target["evaluation_cases"]
    if sc["error"]:
        L += [f"Runner error: `{sc['error']}`", ""]
    L += [f"Passed {sc['n_passed']} of {sc['n_cases']} cases; {sc['n_unseen_passed']} of {sc['n_unseen']} unseen.", ""]
    inputs = lambda c: format_value(c["args"][0]) if len(c["args"]) == 1 else ", ".join(map(format_value, c["args"]))
    index = {canonical(c["args"]): i for i, c in enumerate(cases)}
    refuting = sc["evidence_items_refuting_code"]
    if refuting:
        L += [f"**Contradicted by {len(refuting)} example(s) the model had seen:**", ""]
        L += failure_table([(f"Example {i}: " + inputs(e), format_value(e["expected"]), shown(sc["outputs"], index[canonical(e["args"])]))
                            for i in refuting for e in [target["evidence"][i - 1]]])
    unseen = [i for i, (ok, seen) in enumerate(zip(sc["passed"], target["case_in_evidence"])) if not ok and not seen]
    if unseen:
        L += [f"**Failed unseen cases** (first {min(MAX_FAILURES, len(unseen))} of {len(unseen)}):", ""]
        L += failure_table([(inputs(cases[i]), format_value(cases[i]["expected"]), shown(sc["outputs"], i)) for i in unseen[:MAX_FAILURES]])
    return L


def build(run, manifest, ledger):
    functions, latest = load_functions(), latest_episodes(ledger)
    line = {e["episode_id"]: i for i, e in enumerate(ledger, 1)}
    model = run["sessions"][-1]["environment"]["model"]
    L = [f"# Traces: {manifest['name']}", "",
         f"Model `{model['tag']}`, manifest `{manifest['manifest_sha256'][:16]}`. Every item is copied from the run ledger, "
         "the frozen manifest or `functions.py`. Written reasoning shows what the model said, not proof of how it reached its answer.", "",
         "| Target | " + " | ".join(ARMS) + " |", "|---|---|---|"]
    rows, body = [], []
    for t in manifest["targets"]:
        eps = {a: latest.get((t["target_id"], a)) for a in ARMS}
        rows.append(f"| {t['target_id']} | " + " | ".join(e["outcome"] if e else "not run" for e in eps.values()) + " |")
        body += [f"## {t['target_id']}", "", f"Signature: `{t['signature']}`", "", "**Hidden function** (never shown to the model)", "",
                 *fenced(inspect.getsource(getattr(functions, t["callable"])).strip(), "python"),
                 "**Examples, in the order delivered**", "",
                 *fenced("\n".join(f"{i}. {format_example(e['args'], e['expected'])}" for i, e in enumerate(t["evidence"], 1)), "text")]
        for e in eps.values():
            if e:
                body += trace_arm(t, e, line[e["episode_id"]])
    return "\n".join(L + rows + [""] + body)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir")
    out = Path(ap.parse_args().run_dir)
    run = load_json(out / "run.json")
    manifest = load_json(HERE / "manifests" / f"{run['manifest']}.json")
    if manifest_hash(manifest) != run["identity"]["manifest_sha256"]:
        sys.exit("manifest no longer matches the one used for this run")
    (out / "traces.md").write_text(build(run, manifest, read_jsonl(out / "episodes.jsonl")) + "\n", encoding="utf-8")
    print(f"wrote {out / 'traces.md'}")


if __name__ == "__main__":
    main()
