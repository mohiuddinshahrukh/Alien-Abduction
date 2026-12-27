"""Counts for research questions 1 and 2 of the thesis (Section 5.1 and 5.3), from the recorded joint-study games.

Reads recorded logs only: the paper's snapshot (commit 352d410b, read through git) and the later archive in ../results/.
Runs no model and changes no log. Submitted programs run in the unchanged sandbox image.
Usage: python count.py    (writes results.json and prints a summary; needs git, Docker and the image functionigma-sandbox)
"""
import ast
import collections
import concurrent.futures
import io
import json
import math
import pathlib
import subprocess
import tarfile

HERE = pathlib.Path(__file__).resolve().parent
SNAPSHOT = "352d410b"  # 22 July 2026: reproduces the paper's rounded rates; contains no Mistral games
MODELS = {"gpt-5.4": "GPT-5.4", "gpt-5.4-mini": "GPT-5.4-mini", "mistral-large-3-azure": "Mistral-Large-3",
          "Qwen3.6-35B-A3B-FP8-without-reasoning": "Qwen3.6-35B"}
MODES = {"active_inputs": "active output", "passive_examples": "passive output", "active_pair_checks": "active verdict",
         "passive_labeled_pairs": "passive verdict", "passive_examples_oneshot": "single-turn output",
         "passive_labeled_pairs_oneshot": "single-turn verdict"}


def game(path, interactions, instance):
    parts = path.split("/")
    return {"model": MODELS[parts[1]], "mode": MODES[interactions["mode"]], "game": "/".join(parts[3:5]), "log": interactions,
            "target": instance["callable"], "domain": parts[3][: -len(interactions["mode"]) - 1], "won": bool(interactions["Success"])}


def later_archive():
    root = HERE.parent
    for p in sorted(root.glob("results/*/function_detective/*/*/interactions.json")):
        path = p.relative_to(root).as_posix()
        if path.split("/")[1] in MODELS:
            yield game(path, json.loads(p.read_text(encoding="utf-8")), json.loads((p.parent / "instance.json").read_text(encoding="utf-8")))


def paper_snapshot():
    data = subprocess.run(["git", "archive", SNAPSHOT, "results"], cwd=HERE.parent, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        files = {m.name: tar.extractfile(m).read() for m in tar if m.name.endswith(("/interactions.json", "/instance.json"))}
    for path in sorted(files):
        if path.endswith("/interactions.json"):
            yield game(path, json.loads(files[path]), json.loads(files[path.replace("interactions.json", "instance.json")]))


def exact_p(a, b):
    """Two-sided exact sign test on the targets that only one of two modes solved."""
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2**n) if n else 1.0


def messages(g):
    return [(e["from"], str(e["action"]["content"])) for turn in g["log"]["turns"] for e in turn if e["from"] != e["to"]]


def submission(g):
    s = [str(e["action"]["content"]) for turn in g["log"]["turns"] for e in turn if e["action"]["type"] == "submitted_solution"]
    return s[-1] if s and s[-1].strip() else None


def items(prompt):
    """The numbered example lines of a prompt, read as Python values."""
    block = prompt.split("Preloaded examples:")[1].split("Scoring:")[0].strip()
    return [ast.literal_eval(line.split(". ", 1)[1]) for line in block.splitlines()]


def frame(prompt):
    """A single-turn prompt without its examples and without the one sentence that describes them."""
    head, rest = prompt.split("Preloaded examples:")
    return [line for line in head.splitlines() if not line.startswith("I have already given you")], rest.split("Scoring:")[1]


def evidence(g):
    """What the game master really sent before the submission: (arguments, output, None) or (arguments, proposed output, verdict)."""
    two = g["domain"] in ("two_numbers", "logic")
    gm = [text for sender, text in messages(g) if sender == "GM"]
    answers = [text[len("OUTPUT:"):].strip() for text in gm if text.startswith("OUTPUT:")]
    if g["mode"].startswith("passive"):
        rows = items(gm[0]) + [ast.literal_eval(a) for a in answers]
        if g["mode"] == "passive verdict":
            return [(list(x) if two else [x], y, bool(v)) for (x, y), v in rows]
        return [(list(x) if two else [x], y, None) for x, y in rows]
    asked = [e for e in g["log"]["evaldata"] if e.get("current_mode") != "parser_error"]
    assert len(asked) == len(answers), g["game"]
    # some Mistral games send the two arguments as {"a": 0, "b": 0}; the game master accepts this
    args = [list(e["input"].values()) if isinstance(e["input"], dict) else e["input"] if two else [e["input"]] for e in asked]
    if g["mode"] == "active verdict":
        return [(a, e["predicted_output"], ast.literal_eval(v)) for a, e, v in zip(args, asked, answers)]
    return [(a, ast.literal_eval(v), None) for a, v in zip(args, answers)]


def run(job):
    """Outputs of one submitted program on the given arguments, or None if the program does not load or stops."""
    code, args = job
    cmd = ["docker", "run", "--rm", "--network", "none", "--memory", "256m", "--cpus", "1", "--read-only", "--cap-drop", "ALL", "-i",
           "functionigma-sandbox"]
    try:
        r = subprocess.run(cmd, input=json.dumps({"guessed_code": code, "test_cases": args}), text=True, capture_output=True, timeout=30)
        out = json.loads(r.stdout)
    except (subprocess.TimeoutExpired, json.JSONDecodeError):
        return None
    return out["results"] if out["status"] == "ok" else None


def verdict_on(ev, out):
    """'fits', 'contradicts' or 'crashes' (no contradiction seen, but at least one input could not be run)."""
    if out is None:
        return "crashes"
    failed = False
    for (_, y, v), o in zip(ev, out, strict=True):
        if o == "__ERROR__":
            failed = True
            continue
        if (o == y) != (True if v is None else v):
            return "contradicts"
    return "crashes" if failed else "fits"


def wins(games):
    t = collections.defaultdict(lambda: [0, 0])
    for g in games:
        t[g["model"], g["mode"]][0] += g["won"]
        t[g["model"], g["mode"]][1] += 1
    return {f"{m} | {k}": v for (m, k), v in sorted(t.items())}


def feedback_pairs(games):
    """Single-turn output against single-turn verdict on the same target."""
    by = {(g["model"], g["mode"], g["target"]): g for g in games if g["mode"].startswith("single-turn")}
    res = {}
    for m in sorted({k[0] for k in by}):
        c = collections.Counter()
        for t in sorted({k[2] for k in by if k[0] == m}):
            a, b = by[m, "single-turn output", t], by[m, "single-turn verdict", t]
            c["targets"] += 1
            c["same inputs in the same order"] += [x for x, _ in items(messages(a)[0][1])] == [x for (x, _), _ in items(messages(b)[0][1])]
            c["prompts otherwise identical"] += frame(messages(a)[0][1]) == frame(messages(b)[0][1])
            outcome = {(1, 1): "both", (1, 0): "only output", (0, 1): "only verdict", (0, 0): "neither"}[a["won"], b["won"]]
            c[outcome] += 1
            if a["domain"] == "logic":
                c[f"{outcome}, Boolean targets"] += 1
            c["output answers without accepted submission"] += submission(a) is None
            c["verdict answers without accepted submission"] += submission(b) is None
        res[m] = {**c, "exact two-sided p": round(exact_p(c["only output"], c["only verdict"]), 5)}
    return res


def false_pairs(games):
    """How the wrong outputs in game-master-labelled pairs relate to the correct ones."""
    c = collections.defaultdict(collections.Counter)
    seen = set()
    for g in games:
        if g["mode"] not in ("passive verdict", "single-turn verdict"):
            continue
        p = json.loads((HERE.parent / "results" / next(k for k, v in MODELS.items() if v == g["model"]) / "function_detective" / g["game"]
                        / "instance.json").read_text(encoding="utf-8"))
        truth = {json.dumps(t["args"]): t["expected"] for t in p["test_cases"]}
        for e in p["passive_examples"]:
            key = (g["mode"], g["target"], json.dumps(e["args"]), json.dumps(e["candidate_output"]))
            if e["is_member"] or key in seen:
                continue
            seen.add(key)
            t, y = truth[json.dumps(e["args"])], e["candidate_output"]
            c[g["domain"]]["correct output + '_alt'" if isinstance(t, str) and y == t + "_alt" else "opposite value" if isinstance(t, bool)
                           else f"correct output {y - t:+d}" if isinstance(t, int) else "other"] += 1
    return {k: dict(v.most_common()) for k, v in sorted(c.items())}


def main():
    paper, later = list(paper_snapshot()), list(later_archive())
    todo = []
    fit = collections.defaultdict(collections.Counter)
    for g in later:
        if g["mode"].startswith("single-turn"):
            continue
        c = fit[g["model"], g["mode"], "won" if g["won"] else "lost"]
        c["games"] += 1
        code = submission(g)
        if code is None:
            c["no submission"] += 1
            continue
        ev = evidence(g)
        if not ev:
            c["submitted without evidence"] += 1
            continue
        c["checked"] += 1
        todo.append((g, code, ev))
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        outputs = list(pool.map(run, [(code, [a for a, _, _ in ev]) for _, code, ev in todo]))
    detail = []
    for (g, _, ev), out in zip(todo, outputs, strict=True):
        v = verdict_on(ev, out)
        fit[g["model"], g["mode"], "won" if g["won"] else "lost"][v] += 1
        detail.append({"model": g["model"], "mode": g["mode"], "game": g["game"], "won": g["won"], "items": len(ev), "result": v})
    totals = collections.defaultdict(collections.Counter)
    for (m, _, o), c in fit.items():
        totals[f"{m} | {o}"].update(c)
    out = {"wins_paper_snapshot": wins(paper), "wins_later_archive": wins(later),
           "single_turn_feedback_pairs_paper_snapshot": feedback_pairs(paper), "single_turn_feedback_pairs_later_archive": feedback_pairs(later),
           "false_pairs": false_pairs(later), "submissions_against_evidence": {k: dict(v) for k, v in sorted(totals.items())},
           "submissions_against_evidence_by_mode": {" | ".join(k): dict(v) for k, v in sorted(fit.items())}, "games": detail}
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for part, rows in out.items():
        if part != "games":
            print(f"\n{part}")
            for k, v in rows.items():
                print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
