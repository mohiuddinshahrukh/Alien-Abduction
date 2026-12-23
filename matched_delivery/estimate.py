#!/usr/bin/env python3
"""Projected runtime from the frozen prompts. No model is called.

Speeds default to published base-M1 (8 GPU core) figures for 7B models at 4 bits; replace them
with pilot measurements. Prompt tokens are approximated as bytes / 3.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from matched_delivery.common import HERE, load_json


def estimate(manifest, config, gen, prefill, final_tokens, next_tokens, cached, scoring_s):
    total = responses = 0
    tok = lambda s: len(s.encode()) / 3 + 5
    for t in manifest["targets"]:
        for arm in ("upfront", "sequential"):
            context = 0.0
            for i, msg in enumerate(t["user_messages"][arm], 1):
                last = i == len(t["user_messages"][arm])
                new = tok(msg)
                out = final_tokens if last else next_tokens
                total += (new if cached else context + new) / prefill + out / gen
                context += new + out
                responses += 1
            total += scoring_s
    return responses, total / 60


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gen", type=float, default=14.0, help="generated tokens/s")
    ap.add_argument("--prefill", type=float, default=118.0, help="prompt tokens/s")
    ap.add_argument("--scoring-s", type=float, default=4.0, help="seconds of Docker scoring per episode")
    a = ap.parse_args()
    config = load_json(HERE / "config.json")
    d = config["decoding"]
    print(f"{'manifest':<18}{'responses':>10}{'expected min':>14}{'no cache min':>14}{'worst case min':>16}")
    for name in [s + v for v in ("", "_reasoning") for s in ("pilot", "main_25", "main_50")]:
        m = load_json(HERE / "manifests" / f"{name}.json")
        final = 300 if m.get("answer_style") == "reason_first" else 150
        n, expected = estimate(m, config, a.gen, a.prefill, final, 3, True, a.scoring_s)
        _, nocache = estimate(m, config, a.gen, a.prefill, final, 3, False, a.scoring_s)
        _, worst = estimate(m, config, a.gen, a.prefill, d["max_tokens_final"], d["max_tokens_continue"], False, 60)
        print(f"{name:<18}{n:>10}{expected:>14.1f}{nocache:>14.1f}{worst:>16.1f}")


if __name__ == "__main__":
    main()
