# Repeated function sampling: results of the main run

250 lists from `qwen2.5-coder:7b-instruct-q4_K_M` on 24 December 2026: 50 per signature, 20 functions requested per list. Settings, counting rules and expectations were fixed in `PLAN.md` before the run (commit 24c93fb5).

All 250 lists finished normally with 250 different seeds and no retries. They contain 4,703 functions, of which 4,179 (89%) count under the main rule and 3,645 (78%) are valid under the stricter one. All 559 original functions reproduce their stored outputs.

## H1: a few functions in most lists, many in only one

| Signature | Counted | Distinct | In more than 25 lists | In one list only | Share of the ten most frequent |
|---|---|---|---|---|---|
| One integer | 847 | 148 | 9 | 77/148 (52%) | 53% |
| Two integers | 841 | 125 | 13 | 77/125 (62%) | 56% |
| String | 860 | 234 | 5 | 155/234 (66%) | 38% |
| List of integers | 770 | 168 | 7 | 101/168 (60%) | 48% |
| Two Booleans | 861 | 25 | 9 | 8/25 (32%) | 84% |

Supported for the four non-Boolean signatures. For Booleans only the first half is informative: just 16 functions exist and all 16 recur. The other nine Boolean behaviours are not proper Boolean functions: they fail or return another type on some inputs, for example because they call a function from elsewhere in the list.

## H2: recurring functions are more often in the original GPT-5.4 collection

| Signature | Recurring (2+ lists) | In one list only | Original functions produced |
|---|---|---|---|
| One integer | 12/71 (17%) | 3/77 (4%) | 15/103 (15%) |
| Two integers | 13/48 (27%) | 4/77 (5%) | 17/100 (17%) |
| String | 40/79 (51%) | 10/155 (6%) | 50/109 (46%) |
| List of integers | 23/67 (34%) | 11/101 (11%) | 34/109 (31%) |
| Two Booleans | 16/17 (94%) | 0/8 (0%) | 16/16 (100%) |

Supported in all four non-Boolean signatures, under both counting rules. The Boolean row is trivial, because the original collection contains all 16 functions. No significance test was planned, so none is reported.

## Benchmark targets

| Signature | Lists containing each target (of 50) |
|---|---|
| One integer | `max_with_negative_self` 43; 9 never |
| Two integers | `manhattan_to_pair` 2, `difference_squared` 1; 8 never |
| String | `repeat_three_times` 10, `letters_only` 8, `remove_whitespace` 4; 7 never |
| List of integers | `count_odd_values` 26, `count_distinct_values` 11, `sum_negative_values` 4, `sum_of_positive_squares` 1; 6 never |
| Two Booleans | `bool_from_any_tuple` = `a_or_b_via_if` 50, `both_are_true_identity` 50, `nor_result` 49, `all_or_none` 42, `second_is_majority` = `a_requires_b` 40, `b_without_a` = `difference_negative` 30, `reverse_implication` 23; 0 never |

## Exploratory: joint-study wins on targets the local model produced or never produced

Forty non-Boolean targets; three models with complete archives; all six modes. This was not predicted and cannot show that familiarity causes success, since common functions are also simpler.

| Model | Produced (10 targets) | Never produced (30 targets) |
|---|---|---|
| gpt-5.4 | 50/60 (83%) | 97/180 (54%) |
| gpt-5.4-mini | 23/60 (38%) | 53/180 (29%) |
| mistral-large-3-azure | 14/60 (23%) | 20/180 (11%) |

## Stricter counting rule

| Signature | Distinct | In more than 25 lists | In one list only | Recurring in original | Once in original |
|---|---|---|---|---|---|
| One integer | 128 | 9 | 64 | 12/64 (19%) | 3/64 (5%) |
| Two integers | 112 | 8 | 71 | 13/41 (32%) | 4/71 (6%) |
| String | 220 | 5 | 144 | 40/76 (53%) | 10/144 (7%) |
| List of integers | 121 | 5 | 74 | 23/47 (49%) | 11/74 (15%) |
| Two Booleans | 16 | 9 | 0 | 16/16 (100%) | none |

## Limits

- 50 lists do not exhaust what the model can produce. In the last five lists, each further list still adds about 1.5 to 3.2 new non-Boolean functions on average, so the numbers of distinct functions are lower bounds.
- One model, one prompt, one setting. This does not show how often GPT-5.4 would repeat a function.
- For non-Boolean functions, 'the same' means the same on 200 test inputs. The code of the 12 largest groups per signature was read: the most frequent forms in each are equivalent.
- Function names were not used, and some are wrong: a function called `is_even` may return `x % 2`.

Files: `lists.jsonl` (raw replies), `functions.json`, `summary.json`, `report.md`, `findings.json`, `figures/`.
