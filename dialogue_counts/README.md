# Counts of two dialogue patterns in the joint-study games

These counts support Section 5.3 of the thesis. They use the recorded games in `../results/` for four models (GPT-5.4,
GPT-5.4-mini, Mistral-Large-3, Qwen3.6-35B). No model was run and no log was changed. They were made for the thesis and are
not part of the joint paper.

Run `python count.py` from any folder. It needs Docker and the image `functionigma-sandbox` (built from `../sandbox_runner/`),
because the submitted programs run in the sandbox. It prints a summary and writes `results.json`, which also lists the games.

## 1. Player-written output lines

A game counts once if a player message contains a line that begins with the game master's `OUTPUT:` label.

| Model | Active output | Active verdict | Passive modes |
|---|---|---|---|
| GPT-5.4 | 3/50 | 3/50 | 0/100 |
| GPT-5.4-mini | 46/50 | 22/50 | 0/100 |
| Mistral-Large-3 | 0/50 | 4/50 | 0/100 |
| Qwen3.6-35B | 0/50 | 0/49 | 0/100 |

In 30 of its 50 active-output games GPT-5.4-mini submitted a solution without one real answer from the game master. All 30
contain such a line and all 30 were lost. They are 30 of its 40 losses in this mode.

## 2. Verdicts read as outputs

Boolean targets, active-verdict mode. A loss is eligible if the submitted program runs and the game master gave at least one real
answer. The pattern: the program contradicts the verdicts, but matches every answer if `OUTPUT: True` or `OUTPUT: False` is read
as the function's output instead of as "your pair is correct" or "not correct".

| Model | Eligible losses | Show the pattern |
|---|---|---|
| GPT-5.4 | 6 | 5 |
| GPT-5.4-mini | 5 | 4 |
| Mistral-Large-3 | 5 | 2 |
| Qwen3.6-35B | 4 | 3 |
| All | 20 | 14 |

This is consistent with misreading the verdict. It does not prove what the model did internally.
