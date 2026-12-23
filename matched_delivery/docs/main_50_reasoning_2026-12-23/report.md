# Main report: main_50_reasoning

- Model: `qwen2.5-coder:7b-instruct-q4_K_M`, digest `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`, Ollama 0.40.25
- Commit `3a62c21d71cfad0b31f2e6bef90892c3cf2ffe2e` (uncommitted changes: False); manifest `dfa79c4fc48714ae`
- Eligible pairs: 50 of 50

## Feasibility

| Measure | Value |
|---|---|
| Model responses | 550 |
| Generation speed | 12.6 tokens/s |
| Prompt speed (counts cached tokens) | 535 tokens/s |
| Total episode time | 24.7 min |
| Projected 25 pairs | 12 min |
| Projected 50 pairs | 25 min |
| Peak model memory | 5.5 GB |
| Swap after last episode | total = 8192.00M  used = 6757.38M  free = 1434.62M  (encrypted) |
| Truncated responses | 1 |
| Turns where context could overflow | 0 |
| Infrastructure errors | 0 |

## Protocol compliance

| Measure | upfront | sequential |
|---|---|---|
| episodes | 50 | 50 |
| outcomes | {'wrong_output': 39, 'pass': 9, 'runtime_error': 1, 'no_submission_truncated': 1} | {'wrong_output': 38, 'pass': 10, 'runtime_error': 2} |
| submitted | 49 | 50 |
| submitted strict format | 49 | 50 |
| protocol clean | 49 | 50 |
| continuation kinds | {} | {'ok': 450} |
| all items seen | 50 | 50 |
| code refuted by seen example | 39 | 40 |
| mean case agreement | 41.1% | 40.9% |
| gave reasoning | 50 | 50 |
| mean reasoning words | 66.1 | 54.9 |
| median episode s | 9.746 | 12.8415 |

## Outcomes

| Target | Unique inputs | Unseen cases | upfront | sequential |
|---|---|---|---|---|
| list/sum_excluding_max | 10 | 90 | wrong_output | wrong_output |
| list/count_adjacent_opposite_pairs | 10 | 90 | wrong_output | wrong_output |
| list/count_odd_values | 10 | 90 | wrong_output | wrong_output |
| string/mirror_with_pipe | 10 | 90 | pass | pass |
| numbers/add_seven_if_negative | 10 | 90 | wrong_output | wrong_output |
| numbers/modulo_of_cube_by_eleven | 10 | 90 | wrong_output | wrong_output |
| list/sum_of_positive_squares | 10 | 90 | wrong_output | wrong_output |
| string/repeat_three_times | 10 | 90 | pass | pass |
| logic/a_or_b_via_if | 4 | 0 | wrong_output | pass |
| logic/bool_from_any_tuple | 4 | 0 | pass | pass |
| two_numbers/sum_after_incrementing_first | 10 | 90 | wrong_output | pass |
| two_numbers/sum_plus_larger_abs | 10 | 90 | wrong_output | wrong_output |
| two_numbers/product_mod_seven | 10 | 90 | wrong_output | wrong_output |
| list/sum_palindrome_values | 10 | 90 | wrong_output | wrong_output |
| list/sum_negative_values | 10 | 90 | wrong_output | wrong_output |
| logic/reverse_implication | 4 | 0 | wrong_output | wrong_output |
| numbers/fibonacci_index_small | 10 | 90 | wrong_output | wrong_output |
| string/take_last_three | 10 | 90 | wrong_output | wrong_output |
| logic/nor_result | 4 | 0 | pass | wrong_output |
| logic/a_requires_b | 4 | 0 | wrong_output | wrong_output |
| string/rot13_lowercase_only | 10 | 90 | wrong_output | wrong_output |
| string/keep_whitespace_only | 10 | 90 | wrong_output | wrong_output |
| list/sum_mod_three | 10 | 90 | wrong_output | wrong_output |
| two_numbers/absolute_sum_minus_absolute_difference | 10 | 90 | wrong_output | wrong_output |
| numbers/integer_average_with_ten | 10 | 90 | wrong_output | wrong_output |
| logic/all_or_none | 4 | 0 | wrong_output | wrong_output |
| string/hex_code_points | 10 | 90 | wrong_output | wrong_output |
| logic/difference_negative | 4 | 0 | wrong_output | wrong_output |
| two_numbers/last_digit_sum | 10 | 90 | wrong_output | runtime_error |
| numbers/difference_from_reversed_absolute | 10 | 90 | wrong_output | wrong_output |
| logic/both_are_true_identity | 4 | 0 | pass | pass |
| logic/b_without_a | 4 | 0 | wrong_output | wrong_output |
| two_numbers/manhattan_to_pair | 10 | 90 | wrong_output | wrong_output |
| two_numbers/zero_if_opposite_else_product | 10 | 90 | wrong_output | wrong_output |
| string/strip_and_lowercase | 10 | 90 | wrong_output | wrong_output |
| numbers/absolute_modulus_gap_eleven | 10 | 90 | wrong_output | wrong_output |
| list/sum_neighbors_products | 10 | 90 | runtime_error | wrong_output |
| list/sum_smaller_of_neighbors | 10 | 90 | wrong_output | wrong_output |
| list/count_distinct_values | 10 | 90 | pass | pass |
| numbers/distance_from_square_of_three | 10 | 90 | wrong_output | wrong_output |
| two_numbers/sum_if_negative | 10 | 90 | wrong_output | wrong_output |
| numbers/max_with_negative_self | 10 | 90 | pass | pass |
| two_numbers/triple_sum_minus_product | 10 | 90 | wrong_output | wrong_output |
| numbers/smallest_divisor_ge_two_abs | 10 | 90 | wrong_output | runtime_error |
| logic/second_is_majority | 4 | 0 | wrong_output | wrong_output |
| string/remove_whitespace | 10 | 90 | pass | pass |
| two_numbers/difference_squared | 10 | 90 | no_submission_truncated | wrong_output |
| string/letters_only | 10 | 90 | wrong_output | wrong_output |
| numbers/times_four_mod_nine | 10 | 90 | wrong_output | wrong_output |
| string/prepend_hash | 10 | 90 | pass | pass |

## Primary result

Upfront 18.0%, sequential 20.0%; difference -2.0 points, 95% domain-stratified target bootstrap [-10.0, +4.0]. One model, one greedy run per arm, small sample: descriptive, not a significance claim.

| Set | Pairs | Both | Upfront only | Sequential only | Neither |
|---|---|---|---|---|---|
| All | 50 | 8 | 1 | 2 | 39 |
| list | 10 | 1 | 0 | 0 | 9 |
| logic | 10 | 2 | 1 | 1 | 6 |
| numbers | 10 | 1 | 0 | 0 | 9 |
| string | 10 | 4 | 0 | 0 | 6 |
| two_numbers | 10 | 0 | 0 | 1 | 9 |
| protocol clean pairs only | 49 | 8 | 1 | 2 | 38 |
| strict format required | 50 | 8 | 1 | 2 | 39 |
| compat scorer | 50 | 8 | 1 | 2 | 39 |
| unseen cases only excluding boolean | 40 | 7 | 0 | 1 | 32 |

## Discordant pairs

### logic/a_or_b_via_if

**upfront** `main_50_reasoning:logic/a_or_b_via_if:upfront:1`: wrong_output, 3/4 cases; contradicted by seen examples: [2, 6, 10]

```python
def solution(a, b):
    return True
```

**sequential** `main_50_reasoning:logic/a_or_b_via_if:sequential:1`: pass, 4/4 cases; contradicted by seen examples: none

```python
def solution(a, b):
    return a or b
```

### two_numbers/sum_after_incrementing_first

**upfront** `main_50_reasoning:two_numbers/sum_after_incrementing_first:upfront:1`: wrong_output, 0/100 cases; contradicted by seen examples: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

```python
def solution(a, b):
    return a + b - 1
```

**sequential** `main_50_reasoning:two_numbers/sum_after_incrementing_first:sequential:1`: pass, 100/100 cases; contradicted by seen examples: none

```python
def solution(a, b):
    return a + b + 1
```

### logic/nor_result

**upfront** `main_50_reasoning:logic/nor_result:upfront:1`: pass, 4/4 cases; contradicted by seen examples: none

```python
def solution(a, b):
    return not (a or b)
```

**sequential** `main_50_reasoning:logic/nor_result:sequential:1`: wrong_output, 2/4 cases; contradicted by seen examples: [3, 4, 7, 8]

```python
def solution(a, b):
    return not (a and b)
```

