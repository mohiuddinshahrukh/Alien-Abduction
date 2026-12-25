"""Count two dialogue patterns in the recorded joint-study games (thesis, Section 5.3).

Reads the logs in ../results/ only. Runs no model and changes no log. Submitted programs run in the Docker sandbox.
Usage: python count.py    (writes results.json and prints a summary)
"""
import collections
import glob
import json
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"
MODES = {"active_inputs": "active output", "active_pair_checks": "active verdict",
         "passive_examples": "passive output", "passive_labeled_pairs": "passive verdict"}
RUN = '''
import sys, json
out = []
for c in json.load(sys.stdin):
    try:
        l = {}; exec(c, l)
        f = [v for k, v in l.items() if callable(v) and k != "__builtins__"][0]
        out.append([bool(f(a, b)) for a in (False, True) for b in (False, True)])
    except Exception:
        out.append(None)
print(json.dumps(out))
'''


def load():
    """One row per recorded multi-turn game of the four models in the thesis table."""
    for p in sorted(glob.glob(str(RESULTS / "*/function_detective/*/*/interactions.json"))):
        path = pathlib.Path(p).relative_to(RESULTS)
        d = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
        if "claude" in path.parts[0] or d["mode"] not in MODES:
            continue
        events = [ev for turn in d["turns"] for ev in turn]
        yield {
            "model": path.parts[0], "mode": MODES[d["mode"]], "game": "/".join(path.parts[2:4]), "won": bool(d["Success"]),
            # a player message with a line that begins with the game master's OUTPUT: label
            "wrote_output": any(ev["from"] != "GM" and re.search(r"(?m)^\s*OUTPUT:\s*\S", str(ev["action"]["content"])) for ev in events),
            "submissions": [str(ev["action"]["content"]) for ev in events if ev["action"]["type"] == "submitted_solution"],
            "turn_limit": any(ev["action"]["type"] == "outcome" and "turn limit" in str(ev["action"]["content"]) for ev in events),
            # answers the game master really gave (rejected messages excluded)
            "answers": [x for x in d["evaldata"] if x.get("current_mode") != "parser_error"],
        }


def truth_tables(programs):
    r = subprocess.run(["docker", "run", "--rm", "--network", "none", "--memory", "256m", "--read-only", "--cap-drop", "ALL", "-i",
                        "--entrypoint", "python", "functionigma-sandbox", "-I", "-c", RUN],
                       input=json.dumps(programs), text=True, capture_output=True, check=True)
    return json.loads(r.stdout)


def main():
    games = list(load())
    written = collections.defaultdict(collections.Counter)
    for g in games:
        c = written[f"{g['model']} | {g['mode']}"]
        c["games"] += 1
        c["lost"] += not g["won"]
        c["player_wrote_output"] += g["wrote_output"]
        if g["mode"].startswith("active") and not g["answers"] and not g["turn_limit"]:
            c["submitted_without_real_answer"] += 1
            c["of_these_wrote_output"] += g["wrote_output"]
            c["of_these_lost"] += not g["won"]

    logic = [g for g in games if g["mode"] == "active verdict" and g["game"].startswith("logic")]
    tables = truth_tables([g["submissions"][-1] if g["submissions"] else "" for g in logic])
    read = collections.defaultdict(collections.Counter)
    detail = []
    for g, t in zip(logic, tables, strict=True):
        c = read[g["model"]]
        c["games"] += 1
        c["lost"] += not g["won"]
        if g["won"] or t is None or not g["answers"]:
            continue
        def h(x): return t[2 * x["input"][0] + x["input"][1]]
        fits_verdicts = all((h(x) == x["predicted_output"]) == x["gm_output_label"] for x in g["answers"] if isinstance(x["predicted_output"], bool))
        fits_as_output = all(h(x) == x["gm_output_label"] for x in g["answers"])
        c["eligible_losses"] += 1
        c["contradicts_verdicts_but_fits_them_as_outputs"] += fits_as_output and not fits_verdicts
        detail.append({"model": g["model"], "game": g["game"], "fits_verdicts": fits_verdicts, "fits_verdicts_as_outputs": fits_as_output,
                       "submission_FF_FT_TF_TT": t})
    total = {k: sum(c[k] for c in read.values()) for k in ("games", "lost", "eligible_losses", "contradicts_verdicts_but_fits_them_as_outputs")}
    out = {"player_written_output_lines": {k: dict(v) for k, v in sorted(written.items())},
           "verdict_read_as_output": {**{k: dict(v) for k, v in sorted(read.items())}, "all four models": total},
           "eligible_boolean_losses": detail,
           "games_with_player_written_output": [f"{g['model']}/{g['game']}" for g in games if g["wrote_output"]]}
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for part in ("player_written_output_lines", "verdict_read_as_output"):
        print(f"\n{part}")
        for k, v in out[part].items():
            print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
