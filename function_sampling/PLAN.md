# Repeated function sampling: plan

Status: 24 December 2026. Both pilots are done. The author approved the 250-list main run on
24 December 2026. This version, committed before the main run starts, fixes the settings and counting rules.

## Question

Decided by the author on 24 December 2026: use a local model, because GPT5.4 and the original prompt are not available.

1. When a language model is asked for functions many times, does it keep returning the same few?
2. Do the benchmark functions, which GPT5.4 generated, also come up often from a different model?

This is a related question to the one the supervisor raised, not the same one. It cannot show how often GPT5.4 itself
would repeat a function. It does show whether the benchmark functions are common choices beyond one model, which the
paper names as a limitation (one generator). It changes no existing experiment.

## What the repository already shows

`generated_functions/` holds one list per signature, 559 functions in total. All 50 benchmark functions come
from these lists, 10 per signature. The counts below use only the outputs stored in the files; no function was run.

| Signature | Functions | Distinct names | Distinct stored outputs |
|---|---|---|---|
| `int_to_int` | 106 | 106 | 96 |
| `two_ints_to_int` | 114 | 114 | 83 |
| `list_to_int` | 119 | 119 | 60 |
| `str_to_str` | 110 | 110 | 82 |
| `two_bools_to_bool` | 110 | 110 | 16 |

- **Names hide repeats.** No name repeats within a list, but behaviours do. Functions must be compared by behaviour.
- **The boolean row is exact.** Two booleans have four possible inputs, so only 16 functions exist. All 16 appear;
  the most common one ("a or b") appears 19 times under different names.
- **The ten boolean benchmark functions have only seven distinct behaviours.** The identical pairs are
  `b_without_a` = `difference_negative`, `bool_from_any_tuple` = `a_or_b_via_if`, and
  `second_is_majority` = `a_requires_b`.
- **The other rows are lower bounds on distinct behaviour.** Only four or five inputs per function are stored, so
  different functions can look the same. For example, `count_distinct_values` and `sum_mod_three` match on them.

## What the paper says about the generation

Source: arXiv:2608.03388, Section 4.1.

- **Model:** GPT5.4.
- **Request:** 100 candidate functions per signature.
- **Requirements given to the model:** match the signature exactly, be pure and deterministic, use no imports, stay short.
- **Validation:** the code parses, defines exactly one function with the expected parameters, and runs without error on
  sample inputs.
- **Selection:** 10 functions per signature, drawn at random with a fixed seed.

**Still missing:** the exact wording of the generation prompt, the reply format, the settings (such as reasoning effort),
and whether each list came from one request or several. The lists hold 106 to 119 functions although 100 were
requested. The appendix prompts (Figure 13) and the recorded transcripts are the *game* prompts, where a model guesses a
hidden function. They are not the prompt that created the functions.

## Generation prompt (draft)

Our own wording, based on the requirements in the paper. It is not the original prompt.

```text
Generate 20 different Python functions with this exact signature:

<signature>
<description>

Requirements:
- Match the signature exactly, including parameter names and types.
- Each function must be pure and deterministic.
- Do not use imports.
- Each function must work on its own, without calling the other functions.
- Keep each function short.

Give only the functions, one after another, in a single Python code block.
```

`<signature>` and `<description>` come from the stored files. Code only, to keep local runs short.

## Design

| Item | Plan |
|---|---|
| One sample | One fresh conversation asking for 20 functions of one signature |
| Repeats | 50 per signature, 5 signatures, 250 lists |
| Model | `qwen2.5-coder:7b-instruct-q4_K_M` in Ollama, already installed |
| Prompt | The draft above, fixed before the main run |
| Settings | Temperature 1.0, top_p 1.0, no top_k, repeat penalty 1.0, at most 4,096 tokens (`config.json`) |
| Randomness | A different recorded seed per list |
| Failures | Keep every raw reply. Retry connection errors only, never a bad reply. Report invalid functions |

**Reading a reply.** Code blocks, plain text and numbered lists are accepted. Names that are not valid Python
(`def and gates(...)`) are repaired and flagged, because the behaviour is clear.

**Deciding that two functions are the same**

1. Run each function in the existing Docker image on fixed inputs: all four for booleans, 200 for each other signature,
   including edge cases. Each batch runs in two fresh containers.
2. Same outputs on every input, with matching types, means the same function. Errors are part of the behaviour.
3. For the non-boolean signatures this means "same on all tested inputs", not proven equal. Check the largest groups by hand.

**Which functions count**

- **Main rule:** right number of parameters, deterministic, and a result of the right type on at least half of the inputs.
  This keeps common functions such as `max(items)`, which only fails on an empty list.
- **Sensitivity check:** close to the paper's rules: exact parameter names, no error on the stored sample inputs, and the
  right type on every input.
- Everything excluded is reported with its reason.

**What we count**

- **Main:** in how many of the 50 lists does each function appear at least once? This is the question the supervisor raised.
- **Second:** what share of all generated functions does each one account for? This is needed for booleans, where
  every function may appear in every list and the main count would be flat.

## Expectations, written before any sampling and unchanged since

- **H1:** a few functions appear in most lists, while many appear in only one.
- **H2:** within a signature, functions that recur often are more likely to be in the original GPT5.4 list than functions
  that appear once.

Definitions, fixed before the main run: "most lists" means more than half of the 50; "recurring" means at least two lists.

Both can fail. A flat distribution would count against H1, and equal overlap would count against H2.

## Results to produce

1. A rank-frequency plot per signature: most common function first, then the second, and so on.
2. A table of the most common functions and the share that appear in only one list.
3. A curve of new distinct functions as lists are added, showing whether 50 repeats are enough.
4. The 50 benchmark functions marked on the plot, with how often the local model produces each one, and the overlap
   with all 559 original functions.
5. Exploratory: do the paper's models solve common functions more often than rare ones? This uses existing results.
   Common functions may also be simpler, so it cannot show that familiarity causes success.

## Change after the first pilot

The first pilot asked for 100 functions per list, as the paper did. Based on its first eight lists, the author changed
two things on 24 December 2026, before any main run:

- **20 functions per list instead of 100.** The model padded long lists with trivial variants (`x + 5`, `x + 8`, `x + 10`),
  and one reply said 100 was not feasible and gave 9.
- **Functions must work on their own.** In one Boolean list most functions called other functions in the list, so they
  could not run alone.

**Counting rules, changed after the second pilot.** The first version of the code missed a numbered list entirely, rejected
functions with unusable names, and dropped `max(items)` and similar functions. The rules above fix this. They were set
after seeing pilot data and before any main list, and applied to the unchanged raw replies of both pilots.

The first pilot is kept in `runs/pilot/` with its own settings in `run.json`. Neither pilot is part of the main sample.
Shorter lists differ more from the paper's request for 100 and capture mainly the first functions the model thinks of.

## Pilot results (feasibility only, not findings)

| | 100 per list | 20 per list |
|---|---|---|
| Lists | 10 | 10 |
| Functions written | 880 | 186 |
| Counted | 708 (80%) | 162 (87%) |
| Valid by the stricter rules | 677 | 134 |
| Distinct behaviours, summed over lists | 590 | 140 |
| Of those, also in the original GPT5.4 list | 112 (19%) | 62 (44%) |
| Functions written per list | 9 to 116 | 17 to 20 |
| Time | 41 min | 7 min |

The second pilot projects to about 3 hours for 250 lists.

## Steps

1. Done: sampler and sandbox comparison, with tests. All 559 original functions reproduce their stored outputs.
2. Done: first pilot, 100 per list.
3. Done: second pilot, 20 per list.
4. The 250-list main run, approved. It can stop and resume.
5. Write the plots, analyse, archive the raw replies, and write it up.

## Limits

- The result describes one model, prompt and setting. Another model may favour other functions.
- Generator and prompt both differ from the original, so differences from the GPT5.4 list cannot be assigned to either one.
- A 7B model may write more invalid or repeated functions than GPT5.4. Report both rates.
- Asking for several functions in one reply discourages repeats within that reply. Lists are independent of each other;
  functions inside one list are not.
