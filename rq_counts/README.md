# Counts for research questions 1 and 2

These counts support Sections 5.1 and 5.3 of the thesis. They use recorded joint-study games only: no model was run and no log
was changed. They were made for the thesis after the results were known, so they are exploratory, and they are not part of the
joint paper.

Run `python count.py` from any folder. It takes about a minute and needs git, Docker and the image `functionigma-sandbox` (built
from `../sandbox_runner/`), because the submitted programs run in the unchanged sandbox. It prints a summary and writes `results.json`.

## 1. Wins by model and mode (RQ1)

GPT-5.4, GPT-5.4-mini and Qwen are counted in snapshot `352d410b`, which reproduces the paper's rates. Mistral is only in the later
archive in `../results/`. All 24 counts match the bar heights in `../paper-plots/success_rate_by_model_with_ci.pdf`.

| Model | Active output | Active verdict | Passive output | Passive verdict | Single-turn output | Single-turn verdict |
|---|---|---|---|---|---|---|
| GPT-5.4 | 37 | 14 | 39 | 27 | 41 | 35 |
| GPT-5.4-mini | 10 | 0 | 20 | 11 | 37 | 24 |
| Mistral-Large-3 | 16 | 1 | 17 | 0 | 21 | 4 |
| Qwen3.6-35B | 7 | 0 (of 49) | 2 | 0 | 0 | 0 |

## 2. Exact outputs against verdicts on the same target (RQ1)

The two single-turn modes show the same inputs in the same order, and the prompts are otherwise identical except for the sentence that
introduces the examples. (For Mistral one of the 50 targets has different inputs.)

| Model | Only output solved | Only verdict solved | Both | Neither | Exact two-sided p |
|---|---|---|---|---|---|
| GPT-5.4 | 8 | 2 | 33 | 7 | 0.11 |
| GPT-5.4-mini | 16 | 3 | 21 | 10 | 0.004 |
| Mistral-Large-3 | 17 | 0 | 4 | 29 | < 0.001 |

22 of Mistral's output answers and 34 of its verdict answers were not accepted as submissions. All Qwen answers were rejected.

The wrong outputs in labelled pairs are made by `generate_negative_output` in `../function_detective/utils.py`. For strings all 550 are
the correct output plus `_alt`. For integers they differ from the correct output by 1, 2 or 10. For Booleans they are the opposite value.

## 3. Losing submissions against the evidence received (RQ2)

Lost interactive games. The last submitted program is run on every item the game master had really sent. It *fits* if it agrees with
all outputs and verdicts, and *contradicts* if it disagrees with at least one. *Fails to run* means an error on at least one item and no
contradiction on the others. Values are compared with `==`, as in the benchmark.

| Model | Lost | Not submitted | Submitted without evidence | Fits | Contradicts | Fails to run |
|---|---|---|---|---|---|---|
| GPT-5.4 | 83 | 1 | 1 | 61 | 16 | 4 |
| GPT-5.4-mini | 159 | 28 | 45 | 56 | 27 | 3 |
| Mistral-Large-3 | 166 | 65 | 0 | 22 | 76 | 3 |
| Qwen3.6-35B | 190 | 175 | 0 | 3 | 11 | 1 |

Checks: all 201 winning submissions that followed at least one answer fit their evidence, and in all 484 checked games the hidden target
itself fits the collected evidence. A fit does not show how the model reasoned.
