# Handoff for Claude Code on the author's Mac

Updated 23 December 2026. Read this, then `README.md` (protocol) and `docs/AUDIT.md`.
The thesis repository (`alien-abduction-thesis`, branch `thesis-structure`) holds `EXPERIMENT_PLAN.md`.

## State

- Work happens on branch `local-matched-delivery`, normally in `~/Alien-Abduction`.
- The code-only pilot is done and archived in `docs/pilot_2026-12-23/`.
- The author chose to add brief reasoning before the answer (version 1.1). Its pilot has not been run.
- The main study has not been run and is locked behind `--approve-main`.
- On the Mac: Docker Desktop, image `functionigma-sandbox`, Ollama 0.40.25 and the pinned model are installed.

## Next task: the reasoning pilot

1. Check that the working tree is on this branch and up to date (`git pull --ff-only`). Leave untracked files in `matched_delivery/runs/` alone.
2. Check that Docker and Ollama answer. If Ollama is not running, start `ollama serve` in the background; if Docker is not running, start Docker Desktop.
3. Run the unit tests, then `python3 matched_delivery/run.py preflight`.
4. Run the `pilot_reasoning` manifest, then `analyze.py` and `trace.py`. The exact commands are in `README.md`.
5. Check compliance, truncation (limit 1,024 tokens), whether both arms gave reasoning, reasoning length, timing and swap.
6. Copy the run folder to `docs/pilot_reasoning_<date>/` with a short README like the first pilot's. Commit and push to this branch.
7. Report to the author and stop.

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

1. Does David Schlangen agree with the reasoning step, one run per target and condition, and the sample size? His original message has not been found.
2. 25 or 50 pairs. Recommended: 50.
3. Whether to also run the code-only version on the same targets as a secondary result. Recommended: yes, decided before any main outcome is seen.
4. Scoring rules in force: unambiguous code counts even if the format is slightly off; an early answer is logged and the episode continues.
