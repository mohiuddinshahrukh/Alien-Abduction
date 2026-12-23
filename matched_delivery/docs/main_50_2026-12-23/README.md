# Main study, 23 December 2026: 50 pairs

Primary (code-only, this folder) and secondary ([reasoning first](../main_50_reasoning_2026-12-23/)) runs on the paper's 50 targets, on the author's MacBook Pro M1 (16 GB) from commit `3a62c21`.
Ledgers and `run.json` are unedited copies. The author started the run before David Schlangen's agreement to the design was confirmed.

## Result

| | Upfront | Sequential | Difference (points) | 95% bootstrap interval | Both | Upfront only | Sequential only | Neither |
|---|---|---|---|---|---|---|---|---|
| **Primary: code-only** | 10/50 (20%) | 11/50 (22%) | -2.0 | [-8.0, +4.0] | 9 | 1 | 2 | 38 |
| Secondary: reasoning | 9/50 (18%) | 10/50 (20%) | -2.0 | [-10.0, +4.0] | 8 | 1 | 2 | 39 |

**No sign that delivery mattered for this model.** Only three pairs per version separate the arms, and they go both ways (exact McNemar p = 1.0 in both; computed after the run, not part of the plan).

This does not show that delivery makes no difference:

- **Floor effect.** Both arms failed 38 of 50 targets in the primary run. Those pairs cannot show a difference in success.
- With three discordant pairs, the interval rests on very few targets and may understate the uncertainty.
- One 7B model and one greedy run per arm.

The two versions agree in direction but are not independent confirmation: same targets, evidence and model. `sum_after_incrementing_first` favours upfront in the code-only run and sequential in the reasoning run.

## Failures contradict the examples

| | Failed answers | Contradict an example in the prompt |
|---|---|---|
| Code-only | 79 | 77 |
| Reasoning | 81 | 79 |

So most failures are not caused by too few examples: the model submits code that the evidence already rules out.
Reasoning did not raise success: 19 of 100 answers passed, against 21 of 100 code-only (6 answers lost, 4 gained).

## Compliance

- Both runs: 100 of 100 episodes completed on the first attempt, no infrastructure errors, 450 of 450 `NEXT:` turns correct, all ten examples delivered.
- Code-only: 100 of 100 answers in strict format, none truncated.
- Reasoning: 99 of 100 in strict format. One upfront answer (`difference_squared`) reached the 1,024-token limit without submitting code and counts as a failure, as planned. Its sequential partner also failed, so it does not affect the discordant pairs.
- Reasoning length: median 42 words upfront and 38 sequential (means 66 and 55). Seven replies exceeded 150 words (4 upfront, 3 sequential). All are kept.
- Sensitivity analyses (strict format, protocol-clean pairs, compat scorer) give the same discordant counts. On unseen cases without Boolean targets (40 pairs) they are 1 and 1 for code-only, 0 and 1 for reasoning.

## Verification

- Every logged prompt and evidence item equals the frozen manifest. Re-scoring all 199 submissions with the unchanged `runner.py` reproduces every output and result.
- **Reader bug, fixed after both runs finished.** `analyze.py` first crashed on the code-only ledger: one wrong ROT13 answer returned the character U+0085, which `read_jsonl` treated as a line break. The one-line fix in `common.py` changes how ledgers are read, not the ledger, prompts, replies or scores. The ledger hash was the same before and after, and the reasoning report is byte-identical with and without the fix. Because the fix changes the code hash, these run folders can no longer be resumed; both are complete.
- Time: 11.2 min (code-only) and 24.7 min (reasoning). Swap in use rose from 4.2 GB to 6.8 GB.
