# Matched evidence delivery: upfront vs. sequential

Does a model solve more hidden functions when the same ten ordered input-output examples arrive
in one message, or one per turn over ten turns? This folder is a separate local-model extension.
It changes nothing in `function_detective/`, `results/` or `results_gpt/`.

**Status:** pilot completed on 23 December 2026 ([report](docs/pilot_2026-12-23/README.md)). Afterwards the author added a brief reasoning step (version 1.1); its pilot was completed the same day ([report](docs/pilot_reasoning_2026-12-23/README.md)). The main study (50 pairs, both versions) was run on 23 December 2026 ([results](docs/main_50_2026-12-23/README.md)).
Protocol source: `EXPERIMENT_PLAN.md`, thesis repository, branch `thesis-structure`, commit `ba5bb8b`.
Audit of the existing benchmark: [docs/AUDIT.md](docs/AUDIT.md).

## Protocol

| | Upfront | Sequential |
|---|---|---|
| Model turns | 1 | 10 |
| Examples | all ten in message 1 | example *k* in message *k*, history kept |
| Allowed action | final `SOLVE:` | `NEXT:` on turns 1-9, `SOLVE:` on turn 10 |
| Task text, example lines and order, final-answer block, test cases, scorer, decoding | identical | identical |

- The final-answer block is byte-identical and follows example 10 directly in both arms. No text mentions efficiency or stopping early.
- Delivery follows the schedule, not the reply. An early `SOLVE:` or an invalid reply on turns 1-9 is logged and never executed, and the next example is still sent. Every completed pair therefore has matched evidence.
- **Primary outcome:** the submitted code passes every designated test case. Failing to submit counts as failure.
- **Accepted submissions:** one unambiguous function definition, even if the `SOLVE:` tag or fence is imperfect. Strict-format success is reported separately.
- **Scoring:** the repository's own `sandbox_runner/runner.py`, unchanged. A second "compat" scorer reports how often that runner's limits change a verdict.
- **Retries:** model output is never retried. A failed request to Ollama is retried twice after 5 s. An episode still broken by infrastructure gets one more attempt when the command is re-run. All attempts stay in the ledger.
- **Pairs with an infrastructure-incomplete arm** are left out of the paired difference and listed by name.
- **Run order:** which arm goes first alternates over a seeded target order.

### Two answer styles

| | `*_reasoning` manifests (version 1.1) | plain manifests (version 1.0) |
|---|---|---|
| Role | **secondary**, on the same targets; confirmed by the author on 23 December 2026 before any main run | **primary**, chosen by the author on 23 December 2026, after both pilots and before any main run |
| Final instruction | reason in at most 150 words (state the rule, check it against the examples), then `SOLVE:` | `SOLVE:` with code only |

Everything else is identical: targets, evidence, tests, run order, decoding and turns 1-9. Reasoning is requested once, after example 10, in both arms.

*Why it was added:* in the first pilot the code-only instruction left no room to reason, and failed answers contradicted examples in the prompt. The supervisor had not requested it; whether he agrees is still to be confirmed. This version estimates the effect of delivery **when the model reasons briefly before answering**. Written reasoning is what the model said, not proof of how it reached its answer.

*Why code-only is primary:* reasoning was first chosen as primary. In its pilot, failed answers still contradicted examples in the prompt and fewer answers passed (3 of 10 against 6 of 10); the author then made code-only primary. This rests on five excluded targets. The primary estimand is the effect of delivery **when the model answers with code only**.

If a reply contains `SOLVE:` with code more than once, the last one counts.

### Samples (`manifests/`, selection seed 20261223)

| Manifest | Targets | Source | Role |
|---|---|---|---|
| `pilot` | 5, one per domain | older 25-target pool, disjoint from the paper's 50 | feasibility only |
| `main_25` | 5 per domain | the paper's 50 targets, recorded evidence and tests | not used; subset of `main_50` |
| `main_50` | 10 per domain | all 50; contains `main_25` | **main sample**, chosen by the author on 23 December 2026 before any main run |

Each manifest stores target IDs, function-source hashes, ordered evidence, test cases, seen/unseen flags and every prompt.
Boolean targets have only 4 distinct inputs, so their ten items repeat and **no** test case is unseen. Other targets have 10 distinct items and 90 unseen cases out of 100.

## Model

`qwen2.5-coder:7b-instruct-q4_K_M` in Ollama, digest `dae161e27b0e` (preflight refuses any other digest).

| | |
|---|---|
| Weights | Qwen/Qwen2.5-Coder-7B-Instruct, Apache-2.0 |
| Download | 4.7 GB |
| Context | 32K available, 16,384 used |
| Decoding | temperature 0, top_k 1, repeat penalty 1.0, seed 20261223; at most 128 tokens per `NEXT:` turn and 1,024 for the answer |

It has no hidden reasoning mode, so there is no unlogged thinking to differ between arms. The runner only accepts a loopback address, so it cannot reach a paid API.

## Run it (macOS)

Needs Python 3.9+, Docker Desktop (running) and Ollama. The runner itself has no Python dependencies.

The blocks contain no `#` comments because zsh does not ignore them at the prompt.

One-time setup:

```bash
git clone https://github.com/mohiuddinshahrukh/Alien-Abduction.git
cd Alien-Abduction
git checkout local-matched-delivery
brew install ollama
docker build -t functionigma-sandbox sandbox_runner
```

Start Ollama and leave it running in its own terminal window:

```bash
ollama serve
```

In a second terminal, from the repository root, download the model and check the setup:

```bash
ollama pull qwen2.5-coder:7b-instruct-q4_K_M
python3 -m unittest matched_delivery.tests.test_matched_delivery
python3 matched_delivery/run.py preflight
```

Pilot:

```bash
caffeinate -i python3 matched_delivery/run.py run --manifest pilot_reasoning --out matched_delivery/runs/pilot_reasoning
python3 matched_delivery/analyze.py matched_delivery/runs/pilot_reasoning
python3 matched_delivery/trace.py matched_delivery/runs/pilot_reasoning
```

Main study (50 pairs), **only after the author's explicit yes**:

```bash
caffeinate -i python3 matched_delivery/run.py run --manifest main_50 --out matched_delivery/runs/main_50 --approve-main
python3 matched_delivery/analyze.py matched_delivery/runs/main_50
python3 matched_delivery/trace.py matched_delivery/runs/main_50
```

The secondary reasoning run uses the same three commands with `main_50_reasoning` in place of `main_50`. It is reported separately from the primary result, whatever either shows.

Running the same command again resumes. A run folder rejects changed code, settings, model or manifest.

## Runtime estimate

`python3 matched_delivery/estimate.py`, using 14 generated and 118 prompt tokens/s (published figures for a base M1; see AUDIT). Minutes:

| | Responses | Expected | Without prompt caching | Every reply at its limit |
|---|---|---|---|---|
| pilot | 55 | 3 | 6 | 36 |
| main_25 | 275 | 17 | 28 | 180 |
| main_50 | 550 | 34 | 56 | 360 |

These were the projections before the pilot. Measured in the code-only pilot: 74 s for 5 pairs, which projects to about 6 min for 25 pairs and 12 min for 50. With reasoning, `estimate.py` projected about 5 min for the pilot, 26 min for 25 pairs and 52 min for 50; measured in its pilot: 173 s, which projects to about 14 min for 25 pairs and 29 min for 50.

## Outputs per run folder

`run.json` (model, versions, hardware, commit, settings), `episodes.jsonl` (append-only ledger: every message, reply, timing, evidence seen, code and per-case result), `summary.json`, `pairs.csv`, `report.md` (with discordant pairs for main runs), and `traces.md`: for every target, the hidden function, the examples in order, the reasoning, the submitted code, any seen examples it contradicts and the unseen cases it fails, each with its ledger line.

## Maintenance

`--check` confirms that the committed manifests rebuild exactly.

```bash
python3 matched_delivery/build_manifests.py --check
python3 matched_delivery/audit_recorded_runs.py --out matched_delivery/docs/recorded_run_audit.json --rescore docker
```

Two tests compare against `function_detective/utils.py` and are skipped unless `tomlkit` is installed.
