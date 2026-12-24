"""Answer H1 and H2, compare with the benchmark targets, and draw the two figures. Run after analyze.py main.

Usage: ../.venv/bin/python findings.py      writes runs/main/findings.json and runs/main/figures/
"""
import glob
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import HERE, ROOT, SIGNATURES

OUT = HERE / "runs/main"
RULES = {"main": lambda f: f["counts"], "strict": lambda f: f["status"] == "valid"}
TITLE = {"int_to_int": "One integer", "two_ints_to_int": "Two integers", "str_to_str": "String",
         "list_to_int": "List of integers", "two_bools_to_bool": "Two Booleans"}
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREY = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#c2c2c2"
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"


def curve(lists, repeats=1000):
    """Mean number of distinct functions after 1..n lists, over random list orders."""
    r, acc = random.Random(20261224), [0] * len(lists)
    for _ in range(repeats):
        order, seen = r.sample(lists, len(lists)), set()
        for i, x in enumerate(order):
            seen |= x
            acc[i] += len(seen) / repeats
    return [round(x, 2) for x in acc]


def paper_wins():
    """Wins per target for the models whose archive holds all 300 games: {model: {target: [wins, games]}}."""
    res = {}
    for m in ("gpt-5.4", "gpt-5.4-mini", "mistral-large-3-azure"):
        res[m] = defaultdict(lambda: [0, 0])
        for p in glob.glob(str(ROOT / f"results/{m}/function_detective/*/*/interactions.json")):
            target = json.loads((Path(p).parent / "instance.json").read_text())["callable"]
            res[m][target][0] += bool(json.loads(Path(p).read_text())["Success"])
            res[m][target][1] += 1
        assert sum(k for _, k in res[m].values()) == 300
    return res


def main():
    runs = json.loads((OUT / "functions.json").read_text())
    ref = json.loads((HERE / "reference.json").read_text())["functions"]
    res = {}
    for rule, ok in RULES.items():
        res[rule] = {}
        for s in SIGNATURES:
            mine = [e["functions"] for e in runs if e["signature_key"] == s]
            lists = [{f["fp"] for f in fs if ok(f)} for fs in mine]
            n = Counter(x for x_ in lists for x in x_)
            total = Counter(f["fp"] for fs in mine for f in fs if ok(f))
            orig = {f["fp"] for f in ref[s] if ok(f)}
            bench = defaultdict(list)
            for f in ref[s]:
                if f["benchmark"]:
                    bench[f["fp"]].append(f["name"])
            rec, once = [k for k in n if n[k] > 1], [k for k in n if n[k] == 1]
            res[rule][s] = {
                "lists": len(mine), "written": sum(map(len, mine)), "counted": sum(total.values()), "distinct": len(n),
                "in_most_lists": sum(v > len(mine) / 2 for v in n.values()), "in_one_list": len(once), "recurring": len(rec),
                "recurring_in_original": sum(k in orig for k in rec), "once_in_original": sum(k in orig for k in once),
                "original_distinct": len(orig), "original_produced": len(orig & set(n)),
                "top10_share_of_counted": round(sum(v for _, v in total.most_common(10)) / sum(total.values()), 3),
                "benchmark": sorted(({"names": v, "lists": n.get(k, 0)} for k, v in bench.items()), key=lambda x: -x["lists"]),
                "ranked": [{"lists": v, "original": k in orig, "benchmark": k in bench} for k, v in
                           sorted(n.items(), key=lambda t: (-t[1], t[0]))],
                "curve": curve(lists)}
    produced = {name: b["lists"] for s in SIGNATURES[:4] for b in res["main"][s]["benchmark"] for name in b["names"]}
    res["exploratory_paper_wins"] = {}
    for m, t in sorted(paper_wins().items()):
        g = {"produced": [0, 0, 0], "never": [0, 0, 0]}
        for name, (w, k) in t.items():
            if name in produced:
                c = g["produced" if produced[name] else "never"]
                c[0] += w; c[1] += k; c[2] += 1
        res["exploratory_paper_wins"][m] = {k: {"wins": v[0], "games": v[1], "targets": v[2]} for k, v in g.items()}
    (OUT / "findings.json").write_text(json.dumps(res, indent=1) + "\n")
    figures(res["main"])
    return res


def style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color(GREY)
    ax.tick_params(colors=INK2, labelsize=7.5, length=2)
    ax.grid(axis="y", color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def figures(res):
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
                         "pdf.fonttype": 42, "text.color": INK})
    fig, axes = plt.subplots(2, 3, figsize=(6.3, 4.3), sharey=True)
    for ax, s in zip(axes.flat, SIGNATURES):
        style(ax)
        r = res[s]["ranked"]
        x = range(1, len(r) + 1)
        ax.bar(x, [q["lists"] for q in r], width=1.0, linewidth=0, color=[BLUE if q["original"] else GREY for q in r])
        b = [(i, q["lists"]) for i, q in zip(x, r) if q["benchmark"]]
        ax.scatter([i for i, _ in b], [v + 2.6 for _, v in b], marker="v", s=15, color=ORANGE, linewidths=0, zorder=3, clip_on=False)
        ax.axhline(25, color=INK2, lw=0.7, ls=(0, (3, 3)))
        ax.set_title(TITLE[s], fontsize=8.5, loc="left", color=INK)
        ax.text(0.98, 0.93, f"{res[s]['distinct']} functions\n{res[s]['in_one_list']} in one list only", transform=ax.transAxes,
                ha="right", va="top", fontsize=7.5, color=INK2,
                bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
        ax.set_xlim(0, len(r) + 1)
        ax.set_ylim(0, 55)
        ax.set_yticks([0, 10, 20, 30, 40, 50])
    for ax in axes[:, 0]:
        ax.set_ylabel("Lists containing it (of 50)", fontsize=8, color=INK2)
    for ax in (axes[1, 0], axes[1, 1], axes[0, 2]):
        ax.set_xlabel("Rank of the function", fontsize=8, color=INK2)
    lg = axes[1, 2]
    lg.axis("off")
    lg.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=BLUE), plt.Rectangle((0, 0), 1, 1, color=GREY),
                       plt.Line2D([], [], marker="v", ls="", color=ORANGE, ms=4.5), plt.Line2D([], [], color=INK2, lw=0.7, ls=(0, (3, 3)))],
              labels=["In the GPT-5.4 collection", "Not in it", "Benchmark target", "Half of the lists"],
              loc="center left", frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "figures/rank-frequency.pdf")
    fig.savefig(OUT / "figures/rank-frequency.png", dpi=200)

    fig, ax = plt.subplots(figsize=(5.0, 3.0))
    style(ax)
    for s, c in zip(SIGNATURES, (BLUE, ORANGE, AQUA, YELLOW, MAGENTA)):
        y = res[s]["curve"]
        ax.plot(range(1, len(y) + 1), y, color=c, lw=2, solid_capstyle="round")
        shift = {"int_to_int": 0, "two_ints_to_int": -3}.get(s, 0)
        ax.text(51.2, y[-1] + shift, f"{TITLE[s]} ({round(y[-1])})", va="center", fontsize=8, color=INK)
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 250)
    ax.set_xlabel("Number of lists", fontsize=8, color=INK2)
    ax.set_ylabel("Distinct functions so far", fontsize=8, color=INK2)
    fig.tight_layout()
    fig.savefig(OUT / "figures/accumulation.pdf")
    fig.savefig(OUT / "figures/accumulation.png", dpi=200)


if __name__ == "__main__":
    r = main()
    for rule in RULES:
        for s in SIGNATURES:
            print(rule, s, {k: v for k, v in r[rule][s].items() if k not in ("ranked", "curve", "benchmark")})
    print(json.dumps(r["exploratory_paper_wins"], indent=1))
