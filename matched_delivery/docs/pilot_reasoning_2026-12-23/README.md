# Reasoning pilot (version 1.1), 23 December 2026

The same five excluded targets as the [first pilot](../pilot_2026-12-23/README.md), both arms, run on the author's MacBook Pro M1 (16 GB) from commit `98042d8`.
Files here are unedited copies of the run folder. **Feasibility data only; not evidence about delivery effects.**

## Result: the pipeline works, but reasoning did not fix the contradictions

- 10 of 10 episodes completed; 55 responses; no infrastructure errors, no truncation (limit 1,024 tokens; longest answer 560), no possible context overflow.
- 45 of 45 `NEXT:` turns and 10 of 10 final answers in strict format. All ten answers contain reasoning.
- **One reply broke the 150-word limit:** `first_minus_second` upfront, 229 words. The strict-format check does not test length, so the report still counts it as clean.
- Independent check: every logged prompt and evidence item equals the frozen manifest, and re-scoring all ten submissions with the unchanged `runner.py` reproduces every per-case output and result. The summary files and traces rebuild byte for byte.
- Time: 173 s of episodes. Projection: about 14 min for 25 pairs and 29 min for 50.
- Memory: the model used 5.5 GB. Swap in use was already 4.6 GB before the run and did not grow (4.4 GB after).

## Reasoning length (words)

| Target | upfront | sequential |
|---|---|---|
| implies | 52 | 27 |
| clamp_to_0_9 | 41 | 29 |
| uppercase_str | 37 | 21 |
| list_len | 34 | 29 |
| first_minus_second | 229 | 55 |
| Mean | 78.6 | 32.2 |

Upfront reasoning was longer on all five targets. Without `first_minus_second`, the means are 41.0 and 26.5.

## Compared with the code-only pilot

| Target | upfront: code-only | upfront: reasoning | sequential: code-only | sequential: reasoning |
|---|---|---|---|---|
| implies | fail | fail | fail | fail |
| clamp_to_0_9 | fail | fail | fail | fail |
| uppercase_str | pass | pass | pass | pass |
| list_len | pass | **fail** | pass | pass |
| first_minus_second | pass | **fail** | pass | **fail** |
| Passed | 3 of 5 | 1 of 5 | 3 of 5 | 2 of 5 |

Same targets, evidence, model and decoding; only the final instruction differs. Three answers got worse and none improved. Five targets and one run each cannot show that reasoning hurts in general.

## Points raised for the main study

1. **The reason for adding reasoning was not borne out here.** All seven failed answers contradict examples in the prompt, and their reasoning says or implies that the examples support the rule. Only one reply checked examples one by one; it wrote down wrong arithmetic and mismatches, then concluded "The rule seems to hold for all examples."
2. **Few successes are likely.** With 3 of 10 passes on these easier targets, both arms could score low on the main targets, leaving little information about delivery.
3. **Reasoning length may differ between arms.** If it does in the main study, delivery and amount of reasoning change together, and this should be reported with the result.
