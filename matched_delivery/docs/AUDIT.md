# Audit of the existing benchmark

Read-only audit at `0caaf80f` (`paper-instances-analysis`). Recorded-run counts come from
`audit_recorded_runs.py`; its output is `recorded_run_audit.json`. "Episodes" are folders with an `interactions.json`.

## Findings that affect thesis claims

1. **One-shot zeros for two models are largely a format artefact.** The prompt shows its answer format as a single-quoted Python dictionary, but the parser accepts only strict JSON, and one-shot mode has no second turn. Every Claude Opus 4.8 and Qwen3.6 one-shot reply was rejected. On exact examples:

   | Model | Recorded success | Rejected replies that are valid Python dictionaries | Of those, code correct on all tests |
   |---|---|---|---|
   | Claude Opus 4.8 | 0/32 | 28 | 25 |
   | Qwen3.6-35B (no reasoning) | 0/50 | 16 | 12 |

   So these zeros do not measure induction ability. The published success figure (`paper-plots/success_rate_by_model_with_ci.pdf`) covers Qwen3.6, Mistral, GPT-5.4-mini and GPT-5.4, not Opus, so of these two only Qwen3.6 affects a published number. The re-scoring is a diagnostic, not a corrected result. It ran the unchanged `runner.py` in a disposable container rather than the Docker image; `--rescore docker` reproduces it in the image.
2. **The one-shot/interactive comparison is not matched.** The arms differ in number of examples, turn limit, format-recovery chances and stopping incentive. That is the gap the new experiment closes.
3. **"Ten examples" is not always ten.** Boolean one-shot prompts hold 30 items over 4 distinct inputs. One target, `sum_excluding_max` (instance 00064), holds 7 items for GPT-5.4, GPT-5.4-mini and Mistral, and 3 for Opus: it matches the 3/5/7-example instance files, which reuse the same experiment name and instance number. Before commit `8f69f431` the GPT-5.4 and GPT-5.4-mini episodes held 10 items (see finding 12).
4. **Boolean targets have 4 test cases, not 100**, and all four are normally visible in passive modes.
5. **Passive evidence is drawn from the test cases.** Every passive exact example is also a test case: 10 of 100 for non-Boolean one-shot targets. "Held-out tests" in `function_detective/README.md` is inaccurate.
6. **Opus is incomplete.** 146 of 300 folders contain an episode; the other 154 hold only `instance.json` (6 also have `error.json`). Qwen3.6 lacks one episode. Rates need their own denominators.

## Findings in the code

7. **Consistency metric includes an unseen example (all 454 episodes in the two active modes).** `_seed_prompt_example` records the first test case as observed, but the active prompt never shows it. `observed_pairs` and `internal_consistency_*` therefore include one pair the model did not see. This affects the consistency tables and figures built by `analysis/`. **It does not affect the retrodiction scores:** `hypothesis_retrodiction_analysis.py` reads `evaldata`, which never contains that pair. (For the same reason, passive retrodiction omits the free first example the model did see.)
8. **`turns_used` counts information requests only.** The final `SOLVE:`, format errors and the free first passive example are excluded, and `turns_used_analysis.py` averages successes only. Check this against the paper's turn-budget wording.
9. **Sandbox limits contradict the prompt.** The prompt says anything needed "is already available", but `isinstance`, `round`, `format`, `divmod` and imports are not, a top-level function cannot call itself or another one, and the first function defined is the one tested. By static inspection, at most 15 of 437 failed submissions use such features.
10. **A slow Docker start can count as a wrong answer.** The validator allows 5 s including container start, and a timeout is not classed as an infrastructure failure.
11. **Running the original unit tests overwrites seven committed files** in `function_detective/in/`. If you run them, restore with `git checkout -- function_detective/in`. All 25 passed here (Python 3.12, clemcore 3.7.2).

## Which snapshot matches the paper

12. **The branch tip is not the snapshot behind the reported rates.** Commit `8f69f431` (27 July 2026) replaced all 50 one-shot exact-example episodes for GPT-5.4, GPT-5.4-mini and Mistral. The rates quoted in the thesis match the recorded results before it, for example `352d410b` (22 July):

   | Rate | Quoted | Before (`352d410b`) | Branch tip |
   |---|---|---|---|
   | GPT-5.4 overall | 0.64 | 193/300 = 0.643 | 195/300 = 0.650 |
   | GPT-5.4 one-shot exact | 0.82 | 41/50 | 43/50 |
   | GPT-5.4-mini one-shot exact | 0.74 | 37/50 | 38/50 |

   Counts elsewhere in this audit describe the branch tip. The match identifies a consistent results snapshot, not the code commit used for the original runs.

## How the new experiment avoids these

Exactly ten recorded items per target; plain-text answers with pre-declared tolerant extraction; built-ins listed in the prompt; seen and unseen cases reported separately; timeouts separated from infrastructure faults; its own folder, tests and result location.

All 55 selected targets were checked: recorded outputs match the current `functions.py` on every evidence item and test case.

## Limits of this audit

- The commit used for the original runs is still unknown.
- Three quoted success rates were matched to a results snapshot (finding 12). No figure or other number in the paper was reproduced.
- Nothing has been run against a real local model, Ollama or Docker. The command line was rehearsed with stand-ins for both.

## Hardware and model sources

- Qwen2.5-Coder-7B on an M1 (8 GPU cores, 16 GB): 142.5 prompt and 14.3 generated tokens/s, 4.5 GB peak, with a different engine (oMLX): https://omlx.ai/benchmarks/sfx9x2v3
- LLaMA 7B Q4_0 on a base M1: 118 prompt and 14.2 generated tokens/s: https://github.com/ggml-org/llama.cpp/discussions/4167
- Model tag, digest and size: https://ollama.com/library/qwen2.5-coder/tags
- Licence: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Larger alternative, Qwen3.5-9B (6.6 GB at Q4): more memory pressure on 16 GB, slower, and a switchable reasoning mode that would need controlling.
