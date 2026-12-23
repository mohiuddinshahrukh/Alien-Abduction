# Handoff for Claude Code on the author's Mac

Updated 23 December 2026. Read this, then `README.md` (protocol) and `docs/AUDIT.md`.
The thesis repository (`alien-abduction-thesis`, branch `thesis-structure`) holds `EXPERIMENT_PLAN.md`.

## State

- Work happens on branch `local-matched-delivery`, normally in `~/Alien-Abduction`.
- The code-only pilot is done and archived in `docs/pilot_2026-12-23/`.
- The author chose to add brief reasoning before the answer (version 1.1). Its pilot is done and archived in `docs/pilot_reasoning_2026-12-23/`: the pipeline works, but fewer answers passed than in the code-only pilot (3 of 10 against 6 of 10).
- After both pilots, the author chose **code-only (version 1.0) as the primary version** on 23 December 2026, with reasoning (version 1.1) as a secondary run on the same targets.
- The author chose 50 pairs (`main_50`, `main_50_reasoning`) on 23 December 2026.
- The main study (50 pairs, both versions) is done and archived in `docs/main_50_2026-12-23/` and `docs/main_50_reasoning_2026-12-23/`. Do not re-run it to get a different outcome. Further main runs stay locked behind `--approve-main`.
- On the Mac: Docker Desktop, image `functionigma-sandbox`, Ollama 0.40.25 and the pinned model are installed.

## Next task

None. Wait for the author.

## Needs the author's explicit yes each time

- Any run with `--approve-main`.
- Any change to prompts, parsing, scoring, model, decoding, targets or sample size.
- Installing or upgrading software, including Ollama and the model.
- Merging, opening a pull request, or pushing to any other branch.

## Rules

- Never change `results/`, `results_gpt/`, `function_detective/`, the default branch or the thesis manuscript.
- Do not run `function_detective/test_function_detective.py`: it overwrites committed instance files.
- No paid APIs. Never run model-written code outside the Docker sandbox.
- Never edit or delete a ledger, or re-run episodes to get a different outcome.
- Pilot pass rates are not findings about delivery. Written reasoning is what the model said, not proof of how it decided.
- Changing any `matched_delivery/*.py` file changes the run identity, so make no code changes between starting and finishing a run.

## Open decisions (author and supervisor)

1. Does David Schlangen agree with code-only as primary and reasoning as secondary, one run per target and condition, and the sample size? His original message has not been found.
2. Scoring rules in force: unambiguous code counts even if the format is slightly off; an early answer is logged and the episode continues.
