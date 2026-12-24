"""Evaluate the original 559 functions and a run's lists; write runs/<role>/functions.json, summary.json, report.md."""
import json
import sys
from collections import Counter, defaultdict

import sandbox
from common import HERE, ROOT, SIGNATURES, extract, original, probes, read_lists, sha


def reference():
    """Fingerprints of the original functions, with a check against their stored outputs. Cached by content."""
    cache = HERE / "reference.json"
    key = sha([[original(s)["functions"] for s in SIGNATURES], [probes(s) for s in SIGNATURES], sandbox.RUNNER, "rules-2"])
    if cache.exists():
        c = json.loads(cache.read_text())
        if c["key"] == key:
            return c["functions"]
    bench = {t["callable"] for t in json.loads((ROOT / "matched_delivery/manifests/main_50.json").read_text())["targets"]}
    res = {}
    for s in SIGNATURES:
        fs = original(s)["functions"]
        items = [{"name": f["name"], "code": f["code"], "params": f["params"], "error": None} for f in fs]
        res[s] = sandbox.evaluate(s, items)
        for f, r in zip(fs, res[s], strict=True):
            r["benchmark"] = f["name"] in bench
            r["matches_stored_outputs"] = r.get("sample") == [x["output"] for x in f["sample_runs"]]
    cache.write_text(json.dumps({"key": key, "functions": res}, indent=1) + "\n")
    return res


def main(role):
    ref = reference()
    out = HERE / "runs" / role
    lists = read_lists(out / "lists.jsonl")
    config = json.loads((out / "run.json").read_text())["config"]  # the settings this run actually used
    evaluated = [{"signature_key": r["signature_key"], "index": r["index"], "functions":
                  sandbox.evaluate(r["signature_key"], extract(r["text"]))} for r in lists]
    (out / "functions.json").write_text(json.dumps(evaluated, indent=1) + "\n")
    md = [f"# Function sampling: {role}", "", f"{len(lists)} lists from `{config['model']['tag']}`, "
          f"{config['functions_per_list']} functions requested per list.", "",
          "| List | Written | Counted | Valid by the paper's rules | Distinct | Distinct also in GPT5.4 list | Benchmark behaviours produced | Tokens | Minutes | Ended |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    summary = {"lists": [], "signatures": {}}
    for r, e in zip(lists, evaluated, strict=True):
        s, fs = r["signature_key"], e["functions"]
        orig = {f["fp"] for f in ref[s] if f["counts"]}
        bench = {f["fp"] for f in ref[s] if f["benchmark"]}
        fp = {f["fp"] for f in fs if f["counts"]}
        row = {"signature_key": s, "index": r["index"], "written": len(fs), "counted": sum(f["counts"] for f in fs), "status": Counter(f["status"] for f in fs),
               "distinct": len(fp), "in_original": len(fp & orig), "benchmark": len(fp & bench), "benchmark_total": len(bench),
               "tokens": r["usage"].get("eval_count"), "minutes": round(r["wall_s"] / 60, 1), "ended": r["finish_reason"]}
        summary["lists"].append(row)
        md.append(f"| {s} #{r['index']} | {row['written']} | {row['counted']} | {row['status']['valid']} | {row['distinct']} | {row['in_original']} | "
                  f"{row['benchmark']}/{row['benchmark_total']} | {row['tokens']} | {row['minutes']} | {row['ended']} |")
    for s in SIGNATURES:
        presence, total, names = Counter(), Counter(), defaultdict(Counter)
        mine = [e for e in evaluated if e["signature_key"] == s]
        for e in mine:
            v = [f for f in e["functions"] if f["counts"]]
            presence.update({f["fp"] for f in v})
            total.update(f["fp"] for f in v)
            for f in v:
                names[f["fp"]][f["name"]] += 1
        ranked = sorted(total, key=lambda k: (-presence[k], -total[k], k))
        summary["signatures"][s] = {"lists": len(mine), "distinct": len(total), "in_every_list": sum(n == len(mine) for n in presence.values()),
            "ranked": [{"fp": k, "lists": presence[k], "times": total[k], "names": [n for n, _ in names[k].most_common(4)]} for k in ranked]}
        md += ["", f"## {s}", "", f"{len(total)} distinct functions; {summary['signatures'][s]['in_every_list']} in all {len(mine)} lists.", "",
               "| In lists | Times written | Names used |", "|---|---|---|"]
        md += [f"| {x['lists']} | {x['times']} | {', '.join(f'`{n}`' for n in x['names'])} |" for x in summary["signatures"][s]["ranked"][:12]]
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    (out / "report.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1])
