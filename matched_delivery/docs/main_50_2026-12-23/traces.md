# Traces: main_50

Model `qwen2.5-coder:7b-instruct-q4_K_M`, manifest `966beb4a83ccd5cd`. Every item is copied from the run ledger, the frozen manifest or `functions.py`. Written reasoning shows what the model said, not proof of how it reached its answer.

| Target | upfront | sequential |
|---|---|---|
| list/sum_excluding_max | wrong_output | wrong_output |
| list/count_adjacent_opposite_pairs | wrong_output | wrong_output |
| list/count_odd_values | wrong_output | wrong_output |
| string/mirror_with_pipe | pass | pass |
| numbers/add_seven_if_negative | wrong_output | wrong_output |
| numbers/modulo_of_cube_by_eleven | wrong_output | wrong_output |
| list/sum_of_positive_squares | wrong_output | wrong_output |
| string/repeat_three_times | pass | pass |
| logic/a_or_b_via_if | wrong_output | pass |
| logic/bool_from_any_tuple | pass | pass |
| two_numbers/sum_after_incrementing_first | pass | wrong_output |
| two_numbers/sum_plus_larger_abs | wrong_output | wrong_output |
| two_numbers/product_mod_seven | wrong_output | wrong_output |
| list/sum_palindrome_values | wrong_output | wrong_output |
| list/sum_negative_values | wrong_output | wrong_output |
| logic/reverse_implication | wrong_output | wrong_output |
| numbers/fibonacci_index_small | wrong_output | wrong_output |
| string/take_last_three | wrong_output | wrong_output |
| logic/nor_result | wrong_output | wrong_output |
| logic/a_requires_b | wrong_output | wrong_output |
| string/rot13_lowercase_only | wrong_output | wrong_output |
| string/keep_whitespace_only | wrong_output | wrong_output |
| list/sum_mod_three | wrong_output | wrong_output |
| two_numbers/absolute_sum_minus_absolute_difference | wrong_output | wrong_output |
| numbers/integer_average_with_ten | wrong_output | wrong_output |
| logic/all_or_none | pass | pass |
| string/hex_code_points | pass | pass |
| logic/difference_negative | wrong_output | wrong_output |
| two_numbers/last_digit_sum | wrong_output | wrong_output |
| numbers/difference_from_reversed_absolute | wrong_output | wrong_output |
| logic/both_are_true_identity | pass | pass |
| logic/b_without_a | wrong_output | wrong_output |
| two_numbers/manhattan_to_pair | wrong_output | wrong_output |
| two_numbers/zero_if_opposite_else_product | wrong_output | wrong_output |
| string/strip_and_lowercase | wrong_output | wrong_output |
| numbers/absolute_modulus_gap_eleven | wrong_output | wrong_output |
| list/sum_neighbors_products | wrong_output | wrong_output |
| list/sum_smaller_of_neighbors | wrong_output | wrong_output |
| list/count_distinct_values | wrong_output | wrong_output |
| numbers/distance_from_square_of_three | wrong_output | wrong_output |
| two_numbers/sum_if_negative | wrong_output | wrong_output |
| numbers/max_with_negative_self | pass | pass |
| two_numbers/triple_sum_minus_product | wrong_output | wrong_output |
| numbers/smallest_divisor_ge_two_abs | wrong_output | wrong_output |
| logic/second_is_majority | wrong_output | wrong_output |
| string/remove_whitespace | pass | pass |
| two_numbers/difference_squared | wrong_output | wrong_output |
| string/letters_only | wrong_output | pass |
| numbers/times_four_mod_nine | wrong_output | wrong_output |
| string/prepend_hash | pass | pass |

## list/sum_excluding_max

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of all elements except one maximum value.',
)
def sum_excluding_max(items: List[int]) -> int:
    return sum(items) - max(items) if items else 0
```

**Examples, in the order delivered**

```text
1. ([3, 2, 1], 3)
2. ([-1, 0, 1], -1)
3. ([], 0)
4. ([1, 1], 1)
5. ([2, 1], 1)
6. ([0], 0)
7. ([5, -5, 5], 0)
8. ([1, 2, 3], 3)
9. ([-2, 1, 1, 33, 0], 0)
10. ([-10], 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 1, `main_50:list/sum_excluding_max:upfront:1`

**Submitted code**

```python
def solution(items):
    return max(items, default=0)
```

Passed 5 of 100 cases; 0 of 90 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [-1, 0, 1]` | `-1` | `1` |
| `Example 5: [2, 1]` | `1` | `2` |
| `Example 7: [5, -5, 5]` | `0` | `5` |
| `Example 9: [-2, 1, 1, 33, 0]` | `0` | `33` |
| `Example 10: [-10]` | `0` | `-10` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-27, -2, -2, -2, 2]` | `-33` | `2` |
| `[1, -1, -22, 0, 2, -10]` | `-32` | `2` |
| `[1, 2, 1, 2, -1]` | `3` | `2` |
| `[-44]` | `0` | `-44` |
| `[1]` | `0` | `1` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 2, `main_50:list/sum_excluding_max:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return sum(items)
```

Passed 4 of 100 cases; 2 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [3, 2, 1]` | `3` | `6` |
| `Example 2: [-1, 0, 1]` | `-1` | `0` |
| `Example 4: [1, 1]` | `1` | `2` |
| `Example 5: [2, 1]` | `1` | `3` |
| `Example 7: [5, -5, 5]` | `0` | `5` |
| `Example 8: [1, 2, 3]` | `3` | `6` |
| `Example 9: [-2, 1, 1, 33, 0]` | `0` | `33` |
| `Example 10: [-10]` | `0` | `-10` |

**Failed unseen cases** (first 5 of 88):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-27, -2, -2, -2, 2]` | `-33` | `-31` |
| `[1, -1, -22, 0, 2, -10]` | `-32` | `-30` |
| `[1, 2, 1, 2, -1]` | `3` | `5` |
| `[-44]` | `0` | `-44` |
| `[1]` | `0` | `1` |

## list/count_adjacent_opposite_pairs

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the number of adjacent pairs that are exact opposites.',
)
def count_adjacent_opposite_pairs(items: List[int]) -> int:
    return sum(1 for i in range(len(items) - 1) if items[i] == -items[i + 1])
```

**Examples, in the order delivered**

```text
1. ([5, -5, 5], 2)
2. ([1, 2, 3], 0)
3. ([0], 0)
4. ([3, 2, 1], 0)
5. ([], 0)
6. ([-1, 0, 1], 0)
7. ([2, 1], 0)
8. ([1, 1], 0)
9. ([-2], 0)
10. ([-2, -10, -10], 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 4, `main_50:list/count_adjacent_opposite_pairs:upfront:1`

**Submitted code**

```python
def solution(items):
    return sum(1 for item in items if item > 0)
```

Passed 28 of 100 cases; 23 of 90 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [1, 2, 3]` | `0` | `3` |
| `Example 4: [3, 2, 1]` | `0` | `3` |
| `Example 6: [-1, 0, 1]` | `0` | `1` |
| `Example 7: [2, 1]` | `0` | `2` |
| `Example 8: [1, 1]` | `0` | `2` |

**Failed unseen cases** (first 5 of 67):

| Input | Expected | Model's code returned |
|---|---|---|
| `[0, 0]` | `1` | `0` |
| `[-1, 2]` | `0` | `1` |
| `[-43, -2, 1, 30, 1]` | `0` | `3` |
| `[-1, -24, 10, -10, 2]` | `1` | `2` |
| `[35, -1, -2, -10, 1]` | `0` | `2` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 3, `main_50:list/count_adjacent_opposite_pairs:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return 0
```

Passed 73 of 100 cases; 64 of 90 unseen.

**Contradicted by 1 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [5, -5, 5]` | `2` | `0` |

**Failed unseen cases** (first 5 of 26):

| Input | Expected | Model's code returned |
|---|---|---|
| `[0, 0]` | `1` | `0` |
| `[-1, -24, 10, -10, 2]` | `1` | `0` |
| `[-50, 1, -1, 13, -2]` | `1` | `0` |
| `[-1, 1]` | `1` | `0` |
| `[-34, -10, 1, 10, 10, -10]` | `1` | `0` |

## list/count_odd_values

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns how many elements are odd.',
)
def count_odd_values(items: List[int]) -> int:
    return sum(1 for x in items if x % 2 != 0)
```

**Examples, in the order delivered**

```text
1. ([5, -5, 5], 3)
2. ([0], 0)
3. ([1, 1], 2)
4. ([3, 2, 1], 2)
5. ([1, 2, 3], 2)
6. ([2, 1], 1)
7. ([], 0)
8. ([-1, 0, 1], 2)
9. ([2], 0)
10. ([2, 18, -1], 1)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 5, `main_50:list/count_odd_values:upfront:1`

**Submitted code**

```python
def solution(items):
    return len([x for x in items if x > 0])
```

Passed 34 of 100 cases; 31 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [5, -5, 5]` | `3` | `2` |
| `Example 4: [3, 2, 1]` | `2` | `3` |
| `Example 5: [1, 2, 3]` | `2` | `3` |
| `Example 6: [2, 1]` | `1` | `2` |
| `Example 8: [-1, 0, 1]` | `2` | `1` |
| `Example 9: [2]` | `0` | `1` |
| `Example 10: [2, 18, -1]` | `1` | `2` |

**Failed unseen cases** (first 5 of 59):

| Input | Expected | Model's code returned |
|---|---|---|
| `[26, 44, 1, 1, -10]` | `2` | `4` |
| `[10, 10, 1, -10, -2]` | `1` | `3` |
| `[-42, 34, -10, -2, 2, -1]` | `1` | `2` |
| `[10, 10, -10, -2]` | `0` | `2` |
| `[0, 10, 2, -1, 2]` | `1` | `3` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 6, `main_50:list/count_odd_values:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return len([x for x in items if x > 0])
```

Passed 34 of 100 cases; 31 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [5, -5, 5]` | `3` | `2` |
| `Example 4: [3, 2, 1]` | `2` | `3` |
| `Example 5: [1, 2, 3]` | `2` | `3` |
| `Example 6: [2, 1]` | `1` | `2` |
| `Example 8: [-1, 0, 1]` | `2` | `1` |
| `Example 9: [2]` | `0` | `1` |
| `Example 10: [2, 18, -1]` | `1` | `2` |

**Failed unseen cases** (first 5 of 59):

| Input | Expected | Model's code returned |
|---|---|---|
| `[26, 44, 1, 1, -10]` | `2` | `4` |
| `[10, 10, 1, -10, -2]` | `1` | `3` |
| `[-42, 34, -10, -2, 2, -1]` | `1` | `2` |
| `[10, 10, -10, -2]` | `0` | `2` |
| `[0, 10, 2, -1, 2]` | `1` | `3` |

## string/mirror_with_pipe

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Appends a pipe and the reversed string.',
)
def mirror_with_pipe(text: str) -> str:
    return text + '|' + text[::-1]
```

**Examples, in the order delivered**

```text
1. ('a', 'a|a')
2. ('ab', 'ab|ba')
3. ('', '|')
4. ('123', '123|321')
5. ('hello', 'hello|olleh')
6. ('   ', '   |   ')
7. (' ', ' | ')
8. ('a-b', 'a-b|b-a')
9. ('A', 'A|A')
10. ('aba', 'aba|aba')
```

### Upfront: pass

Source: `episodes.jsonl` line 8, `main_50:string/mirror_with_pipe:upfront:1`

**Submitted code**

```python
def solution(text):
    return text + '|' + text[::-1]
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 7, `main_50:string/mirror_with_pipe:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return text + '|' + text[::-1]
```

Passed 100 of 100 cases; 90 of 90 unseen.

## numbers/add_seven_if_negative

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Adds seven to negative inputs and returns nonnegative inputs unchanged.',
)
def add_seven_if_negative(x: int) -> int:
    if x < 0:
        return x + 7
    return x
```

**Examples, in the order delivered**

```text
1. (2, 2)
2. (1000, 1000)
3. (-99, -92)
4. (-1, 6)
5. (10, 10)
6. (99, 99)
7. (-1000, -993)
8. (1, 1)
9. (0, 0)
10. (-2, 5)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 9, `main_50:numbers/add_seven_if_negative:upfront:1`

**Submitted code**

```python
def solution(x):
    return x + 3
```

Passed 0 of 100 cases; 0 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 2` | `2` | `5` |
| `Example 2: 1000` | `1000` | `1003` |
| `Example 3: -99` | `-92` | `-96` |
| `Example 4: -1` | `6` | `2` |
| `Example 5: 10` | `10` | `13` |
| `Example 6: 99` | `99` | `102` |
| `Example 7: -1000` | `-993` | `-997` |
| `Example 8: 1` | `1` | `4` |
| `Example 9: 0` | `0` | `3` |
| `Example 10: -2` | `5` | `1` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10` | `-3` | `-7` |
| `-4` | `3` | `-1` |
| `5` | `5` | `8` |
| `50` | `50` | `53` |
| `45` | `45` | `48` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 10, `main_50:numbers/add_seven_if_negative:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return x
```

Passed 51 of 100 cases; 45 of 90 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 3: -99` | `-92` | `-99` |
| `Example 4: -1` | `6` | `-1` |
| `Example 7: -1000` | `-993` | `-1000` |
| `Example 10: -2` | `5` | `-2` |

**Failed unseen cases** (first 5 of 45):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10` | `-3` | `-10` |
| `-4` | `3` | `-4` |
| `-48` | `-41` | `-48` |
| `-3` | `4` | `-3` |
| `-49` | `-42` | `-49` |

## numbers/modulo_of_cube_by_eleven

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the cube of the input modulo eleven.',
)
def modulo_of_cube_by_eleven(x: int) -> int:
    return (x * x * x) % 11
```

**Examples, in the order delivered**

```text
1. (10, 10)
2. (-1, 10)
3. (-10, 1)
4. (-1000, 1)
5. (0, 0)
6. (1, 1)
7. (-99, 0)
8. (1000, 10)
9. (2, 8)
10. (-2, 3)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 12, `main_50:numbers/modulo_of_cube_by_eleven:upfront:1`

**Submitted code**

```python
def solution(x):
    return abs(x) % 10
```

Passed 8 of 100 cases; 6 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 10` | `10` | `0` |
| `Example 2: -1` | `10` | `1` |
| `Example 3: -10` | `1` | `0` |
| `Example 4: -1000` | `1` | `0` |
| `Example 7: -99` | `0` | `9` |
| `Example 8: 1000` | `10` | `0` |
| `Example 9: 2` | `8` | `2` |
| `Example 10: -2` | `3` | `2` |

**Failed unseen cases** (first 5 of 84):

| Input | Expected | Model's code returned |
|---|---|---|
| `99` | `0` | `9` |
| `49` | `4` | `9` |
| `-25` | `6` | `5` |
| `44` | `0` | `4` |
| `11` | `0` | `1` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 11, `main_50:numbers/modulo_of_cube_by_eleven:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return abs(x) % 10
```

Passed 8 of 100 cases; 6 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 10` | `10` | `0` |
| `Example 2: -1` | `10` | `1` |
| `Example 3: -10` | `1` | `0` |
| `Example 4: -1000` | `1` | `0` |
| `Example 7: -99` | `0` | `9` |
| `Example 8: 1000` | `10` | `0` |
| `Example 9: 2` | `8` | `2` |
| `Example 10: -2` | `3` | `2` |

**Failed unseen cases** (first 5 of 84):

| Input | Expected | Model's code returned |
|---|---|---|
| `99` | `0` | `9` |
| `49` | `4` | `9` |
| `-25` | `6` | `5` |
| `44` | `0` | `4` |
| `11` | `0` | `1` |

## list/sum_of_positive_squares

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of squares of positive values.',
)
def sum_of_positive_squares(items: List[int]) -> int:
    return sum(x * x for x in items if x > 0)
```

**Examples, in the order delivered**

```text
1. ([5, -5, 5], 50)
2. ([], 0)
3. ([0], 0)
4. ([1, 1], 2)
5. ([1, 2, 3], 14)
6. ([-1, 0, 1], 1)
7. ([2, 1], 5)
8. ([3, 2, 1], 14)
9. ([10, -1, -1, 10], 200)
10. ([2, 0, 2, 2, 1], 13)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 13, `main_50:list/sum_of_positive_squares:upfront:1`

**Submitted code**

```python
def solution(items):
    return sum(x * x for x in items)
```

Passed 21 of 100 cases; 14 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [5, -5, 5]` | `50` | `75` |
| `Example 6: [-1, 0, 1]` | `1` | `2` |
| `Example 9: [10, -1, -1, 10]` | `200` | `202` |

**Failed unseen cases** (first 5 of 76):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-1]` | `0` | `1` |
| `[-1, 10, -34, 1]` | `101` | `1258` |
| `[10, 1, -2, -1, 2]` | `105` | `110` |
| `[-1, -10]` | `0` | `101` |
| `[-1, 1, -2, -2]` | `1` | `10` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 14, `main_50:list/sum_of_positive_squares:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return sum(x * x for x in items)
```

Passed 21 of 100 cases; 14 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [5, -5, 5]` | `50` | `75` |
| `Example 6: [-1, 0, 1]` | `1` | `2` |
| `Example 9: [10, -1, -1, 10]` | `200` | `202` |

**Failed unseen cases** (first 5 of 76):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-1]` | `0` | `1` |
| `[-1, 10, -34, 1]` | `101` | `1258` |
| `[10, 1, -2, -1, 2]` | `105` | `110` |
| `[-1, -10]` | `0` | `101` |
| `[-1, 1, -2, -2]` | `1` | `10` |

## string/repeat_three_times

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Repeats the string three times.',
)
def repeat_three_times(text: str) -> str:
    return text * 3
```

**Examples, in the order delivered**

```text
1. ('   ', '         ')
2. ('aA', 'aAaAaA')
3. ('123', '123123123')
4. ('a', 'aaa')
5. ('ab', 'ababab')
6. ('a-b', 'a-ba-ba-b')
7. (' ', '   ')
8. ('aba', 'abaabaaba')
9. ('', '')
10. ('hello', 'hellohellohello')
```

### Upfront: pass

Source: `episodes.jsonl` line 16, `main_50:string/repeat_three_times:upfront:1`

**Submitted code**

```python
def solution(text):
    return text * 3
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 15, `main_50:string/repeat_three_times:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return text * 3
```

Passed 100 of 100 cases; 90 of 90 unseen.

## logic/a_or_b_via_if

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when either input is True using conditionals.',
)
def a_or_b_via_if(a: bool, b: bool) -> bool:
    if a:
        return True
    if b:
        return True
    return False
```

**Examples, in the order delivered**

```text
1. ((False, True), True)
2. ((False, False), False)
3. ((True, False), True)
4. ((True, True), True)
5. ((False, True), True)
6. ((False, False), False)
7. ((True, False), True)
8. ((True, True), True)
9. ((False, True), True)
10. ((False, False), False)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 17, `main_50:logic/a_or_b_via_if:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return True
```

Passed 3 of 4 cases; 0 of 0 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: False, False` | `False` | `True` |
| `Example 6: False, False` | `False` | `True` |
| `Example 10: False, False` | `False` | `True` |

### Sequential: pass

Source: `episodes.jsonl` line 18, `main_50:logic/a_or_b_via_if:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a or b
```

Passed 4 of 4 cases; 0 of 0 unseen.

## logic/bool_from_any_tuple

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when any value in the tuple of inputs is True.',
)
def bool_from_any_tuple(a: bool, b: bool) -> bool:
    return any((a, b))
```

**Examples, in the order delivered**

```text
1. ((False, True), True)
2. ((True, True), True)
3. ((False, False), False)
4. ((True, False), True)
5. ((False, True), True)
6. ((True, True), True)
7. ((False, False), False)
8. ((True, False), True)
9. ((False, True), True)
10. ((True, True), True)
```

### Upfront: pass

Source: `episodes.jsonl` line 20, `main_50:logic/bool_from_any_tuple:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a or b
```

Passed 4 of 4 cases; 0 of 0 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 19, `main_50:logic/bool_from_any_tuple:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a or b
```

Passed 4 of 4 cases; 0 of 0 unseen.

## two_numbers/sum_after_incrementing_first

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the sum after increasing the first integer by one.',
)
def sum_after_incrementing_first(a: int, b: int) -> int:
    return (a + 1) + b
```

**Examples, in the order delivered**

```text
1. ((-2, -10), -11)
2. ((99, -2), 98)
3. ((1, -2), 0)
4. ((10, 0), 11)
5. ((1, 99), 101)
6. ((0, 1), 2)
7. ((-2, 1), 0)
8. ((-2, -1000), -1001)
9. ((0, 1000), 1001)
10. ((1, -1), 1)
```

### Upfront: pass

Source: `episodes.jsonl` line 21, `main_50:two_numbers/sum_after_incrementing_first:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a + b + 1
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: wrong_output

Source: `episodes.jsonl` line 22, `main_50:two_numbers/sum_after_incrementing_first:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a + b
```

Passed 0 of 100 cases; 0 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -2, -10` | `-11` | `-12` |
| `Example 2: 99, -2` | `98` | `97` |
| `Example 3: 1, -2` | `0` | `-1` |
| `Example 4: 10, 0` | `11` | `10` |
| `Example 5: 1, 99` | `101` | `100` |
| `Example 6: 0, 1` | `2` | `1` |
| `Example 7: -2, 1` | `0` | `-1` |
| `Example 8: -2, -1000` | `-1001` | `-1002` |
| `Example 9: 0, 1000` | `1001` | `1000` |
| `Example 10: 1, -1` | `1` | `0` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `-2, -1` | `-2` | `-3` |
| `2, -10` | `-7` | `-8` |
| `1, 1000` | `1002` | `1001` |
| `-10, -1` | `-10` | `-11` |
| `0, 0` | `1` | `0` |

## two_numbers/sum_plus_larger_abs

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the sum plus the larger absolute value.',
)
def sum_plus_larger_abs(a: int, b: int) -> int:
    return a + b + max(abs(a), abs(b))
```

**Examples, in the order delivered**

```text
1. ((10, 1), 21)
2. ((-10, -99), -10)
3. ((99, 1000), 2099)
4. ((10, -2), 18)
5. ((-99, -10), -10)
6. ((-10, 1000), 1990)
7. ((0, -10), 0)
8. ((-1000, 0), 0)
9. ((1, 0), 2)
10. ((-2, 99), 196)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 24, `main_50:two_numbers/sum_plus_larger_abs:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a + b + abs(a - b)
```

Passed 21 of 100 cases; 18 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 10, 1` | `21` | `20` |
| `Example 2: -10, -99` | `-10` | `-20` |
| `Example 3: 99, 1000` | `2099` | `2000` |
| `Example 4: 10, -2` | `18` | `20` |
| `Example 5: -99, -10` | `-10` | `-20` |
| `Example 6: -10, 1000` | `1990` | `2000` |
| `Example 10: -2, 99` | `196` | `198` |

**Failed unseen cases** (first 5 of 72):

| Input | Expected | Model's code returned |
|---|---|---|
| `10, 1000` | `2010` | `2000` |
| `-10, 2` | `2` | `4` |
| `2, -99` | `2` | `4` |
| `-99, 10` | `10` | `20` |
| `99, 2` | `200` | `198` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 23, `main_50:two_numbers/sum_plus_larger_abs:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a + b + 1
```

Passed 7 of 100 cases; 6 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 10, 1` | `21` | `12` |
| `Example 2: -10, -99` | `-10` | `-108` |
| `Example 3: 99, 1000` | `2099` | `1100` |
| `Example 4: 10, -2` | `18` | `9` |
| `Example 5: -99, -10` | `-10` | `-108` |
| `Example 6: -10, 1000` | `1990` | `991` |
| `Example 7: 0, -10` | `0` | `-9` |
| `Example 8: -1000, 0` | `0` | `-999` |
| `Example 10: -2, 99` | `196` | `98` |

**Failed unseen cases** (first 5 of 84):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99, 0` | `0` | `-98` |
| `10, 1000` | `2010` | `1011` |
| `-10, 2` | `2` | `-7` |
| `2, -99` | `2` | `-96` |
| `-99, 10` | `10` | `-88` |

## two_numbers/product_mod_seven

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the product reduced modulo 7.',
)
def product_mod_seven(a: int, b: int) -> int:
    return (a * b) % 7
```

**Examples, in the order delivered**

```text
1. ((1, 10), 3)
2. ((-10, 1), 4)
3. ((10, -99), 4)
4. ((-99, 0), 0)
5. ((-1000, 0), 0)
6. ((-2, -1), 2)
7. ((99, 0), 0)
8. ((-1000, -99), 6)
9. ((-99, 2), 5)
10. ((1000, -2), 2)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 25, `main_50:two_numbers/product_mod_seven:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return abs(a) + abs(b) - abs(a + b)
```

Passed 18 of 100 cases; 15 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1, 10` | `3` | `0` |
| `Example 2: -10, 1` | `4` | `2` |
| `Example 3: 10, -99` | `4` | `20` |
| `Example 6: -2, -1` | `2` | `0` |
| `Example 8: -1000, -99` | `6` | `0` |
| `Example 9: -99, 2` | `5` | `4` |
| `Example 10: 1000, -2` | `2` | `4` |

**Failed unseen cases** (first 5 of 75):

| Input | Expected | Model's code returned |
|---|---|---|
| `1000, 10` | `4` | `0` |
| `2, -1` | `5` | `2` |
| `1, -10` | `4` | `2` |
| `-10, 10` | `5` | `20` |
| `10, -2` | `1` | `4` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 26, `main_50:two_numbers/product_mod_seven:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return abs(a) + abs(b)
```

Passed 3 of 100 cases; 3 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1, 10` | `3` | `11` |
| `Example 2: -10, 1` | `4` | `11` |
| `Example 3: 10, -99` | `4` | `109` |
| `Example 4: -99, 0` | `0` | `99` |
| `Example 5: -1000, 0` | `0` | `1000` |
| `Example 6: -2, -1` | `2` | `3` |
| `Example 7: 99, 0` | `0` | `99` |
| `Example 8: -1000, -99` | `6` | `1099` |
| `Example 9: -99, 2` | `5` | `101` |
| `Example 10: 1000, -2` | `2` | `1002` |

**Failed unseen cases** (first 5 of 87):

| Input | Expected | Model's code returned |
|---|---|---|
| `1000, 10` | `4` | `1010` |
| `-10, 0` | `0` | `10` |
| `2, -1` | `5` | `3` |
| `1, -10` | `4` | `11` |
| `-10, 10` | `5` | `20` |

## list/sum_palindrome_values

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of values whose absolute decimal form is a palindrome.',
)
def sum_palindrome_values(items: List[int]) -> int:
    return sum(x for x in items if str(abs(x)) == str(abs(x))[::-1])
```

**Examples, in the order delivered**

```text
1. ([-1, 0, 1], 0)
2. ([1, 2, 3], 6)
3. ([1, 1], 2)
4. ([0], 0)
5. ([2, 1], 3)
6. ([1], 1)
7. ([5, -5, 5], 5)
8. ([], 0)
9. ([3, 2, 1], 6)
10. ([1, -10, 10, 0, -2], -1)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 28, `main_50:list/sum_palindrome_values:upfront:1`

**Submitted code**

```python
def solution(items):
    return sum(items)
```

Passed 40 of 100 cases; 30 of 90 unseen.

**Failed unseen cases** (first 5 of 60):

| Input | Expected | Model's code returned |
|---|---|---|
| `[16]` | `0` | `16` |
| `[0, -10]` | `0` | `-10` |
| `[-2, -2, -32]` | `-4` | `-36` |
| `[-1, -36, 2, -10, 1]` | `2` | `-44` |
| `[2, -10, 12, 1, -10]` | `3` | `-5` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 27, `main_50:list/sum_palindrome_values:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return sum(items)
```

Passed 40 of 100 cases; 30 of 90 unseen.

**Failed unseen cases** (first 5 of 60):

| Input | Expected | Model's code returned |
|---|---|---|
| `[16]` | `0` | `16` |
| `[0, -10]` | `0` | `-10` |
| `[-2, -2, -32]` | `-4` | `-36` |
| `[-1, -36, 2, -10, 1]` | `2` | `-44` |
| `[2, -10, 12, 1, -10]` | `3` | `-5` |

## list/sum_negative_values

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of all negative integers.',
)
def sum_negative_values(items: List[int]) -> int:
    return sum(x for x in items if x < 0)
```

**Examples, in the order delivered**

```text
1. ([-1, 0, 1], -1)
2. ([2, 1], 0)
3. ([3, 2, 1], 0)
4. ([1, 1], 0)
5. ([], 0)
6. ([1, 2, 3], 0)
7. ([0], 0)
8. ([-4], -4)
9. ([5, -5, 5], -5)
10. ([-1], -1)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 29, `main_50:list/sum_negative_values:upfront:1`

**Submitted code**

```python
def solution(items):
    return min(items) if items else 0
```

Passed 38 of 100 cases; 32 of 90 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [2, 1]` | `0` | `1` |
| `Example 3: [3, 2, 1]` | `0` | `1` |
| `Example 4: [1, 1]` | `0` | `1` |
| `Example 6: [1, 2, 3]` | `0` | `1` |

**Failed unseen cases** (first 5 of 58):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-1, 10, 26, 1, -1]` | `-2` | `-1` |
| `[1, 1, 10, 1]` | `0` | `1` |
| `[1, -1, -2]` | `-3` | `-2` |
| `[2]` | `0` | `2` |
| `[-2, 49, 2, 2, -1]` | `-3` | `-2` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 30, `main_50:list/sum_negative_values:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return min(items) if items else 0
```

Passed 38 of 100 cases; 32 of 90 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [2, 1]` | `0` | `1` |
| `Example 3: [3, 2, 1]` | `0` | `1` |
| `Example 4: [1, 1]` | `0` | `1` |
| `Example 6: [1, 2, 3]` | `0` | `1` |

**Failed unseen cases** (first 5 of 58):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-1, 10, 26, 1, -1]` | `-2` | `-1` |
| `[1, 1, 10, 1]` | `0` | `1` |
| `[1, -1, -2]` | `-3` | `-2` |
| `[2]` | `0` | `2` |
| `[-2, 49, 2, 2, -1]` | `-3` | `-2` |

## logic/reverse_implication

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when b implies a.',
)
def reverse_implication(a: bool, b: bool) -> bool:
    return (not b) or a
```

**Examples, in the order delivered**

```text
1. ((True, False), True)
2. ((False, True), False)
3. ((True, True), True)
4. ((False, False), True)
5. ((True, False), True)
6. ((False, True), False)
7. ((True, True), True)
8. ((False, False), True)
9. ((True, False), True)
10. ((False, True), False)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 32, `main_50:logic/reverse_implication:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 1 of 4 cases; 0 of 0 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: False, True` | `False` | `True` |
| `Example 3: True, True` | `True` | `False` |
| `Example 4: False, False` | `True` | `False` |
| `Example 6: False, True` | `False` | `True` |
| `Example 7: True, True` | `True` | `False` |
| `Example 8: False, False` | `True` | `False` |
| `Example 10: False, True` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 31, `main_50:logic/reverse_implication:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 1 of 4 cases; 0 of 0 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: False, True` | `False` | `True` |
| `Example 3: True, True` | `True` | `False` |
| `Example 4: False, False` | `True` | `False` |
| `Example 6: False, True` | `False` | `True` |
| `Example 7: True, True` | `True` | `False` |
| `Example 8: False, False` | `True` | `False` |
| `Example 10: False, True` | `False` | `True` |

## numbers/fibonacci_index_small

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the Fibonacci number at position abs(x) modulo twenty.',
)
def fibonacci_index_small(x: int) -> int:
    n = abs(x) % 20
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

**Examples, in the order delivered**

```text
1. (2, 1)
2. (10, 55)
3. (-10, 55)
4. (-1, 1)
5. (0, 0)
6. (1, 1)
7. (-99, 4181)
8. (-1000, 0)
9. (99, 4181)
10. (1000, 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 33, `main_50:numbers/fibonacci_index_small:upfront:1`

**Submitted code**

```python
def solution(x):
    return x * (x + 1) // 2 if x >= 0 else x * (x - 1) // 2
```

Passed 5 of 100 cases; 0 of 90 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 2` | `1` | `3` |
| `Example 7: -99` | `4181` | `4950` |
| `Example 8: -1000` | `0` | `500500` |
| `Example 9: 99` | `4181` | `4950` |
| `Example 10: 1000` | `0` | `500500` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `-2` | `1` | `3` |
| `-16` | `987` | `136` |
| `38` | `2584` | `741` |
| `32` | `144` | `528` |
| `43` | `2` | `946` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 34, `main_50:numbers/fibonacci_index_small:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return x * (x + 1) // 2 if x >= 0 else -x * (x - 1) // 2
```

Passed 3 of 100 cases; 0 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 2` | `1` | `3` |
| `Example 3: -10` | `55` | `-55` |
| `Example 4: -1` | `1` | `-1` |
| `Example 7: -99` | `4181` | `-4950` |
| `Example 8: -1000` | `0` | `-500500` |
| `Example 9: 99` | `4181` | `4950` |
| `Example 10: 1000` | `0` | `500500` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `-2` | `1` | `-3` |
| `-16` | `987` | `-136` |
| `38` | `2584` | `741` |
| `32` | `144` | `528` |
| `43` | `2` | `946` |

## string/take_last_three

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Returns up to the last three characters.',
)
def take_last_three(text: str) -> str:
    return text[-3:]
```

**Examples, in the order delivered**

```text
1. ('a-b', 'a-b')
2. ('hello', 'llo')
3. ('   ', '   ')
4. ('aba', 'aba')
5. ('ab', 'ab')
6. (' ', ' ')
7. ('hello world', 'rld')
8. ('A', 'A')
9. ('aA', 'aA')
10. ('a', 'a')
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 36, `main_50:string/take_last_three:upfront:1`

**Submitted code**

```python
def solution(text):
    return text[1:]
```

Passed 11 of 100 cases; 11 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 'a-b'` | `'a-b'` | `'-b'` |
| `Example 2: 'hello'` | `'llo'` | `'ello'` |
| `Example 3: '   '` | `'   '` | `'  '` |
| `Example 4: 'aba'` | `'aba'` | `'ba'` |
| `Example 5: 'ab'` | `'ab'` | `'b'` |
| `Example 6: ' '` | `' '` | `''` |
| `Example 7: 'hello world'` | `'rld'` | `'ello world'` |
| `Example 8: 'A'` | `'A'` | `''` |
| `Example 9: 'aA'` | `'aA'` | `'A'` |
| `Example 10: 'a'` | `'a'` | `''` |

**Failed unseen cases** (first 5 of 79):

| Input | Expected | Model's code returned |
|---|---|---|
| `'123'` | `'123'` | `'23'` |
| `'bXROc35M9C3F'` | `'C3F'` | `'XROc35M9C3F'` |
| `'12345'` | `'345'` | `'2345'` |
| `'I_AN5djRvLdH'` | `'LdH'` | `'_AN5djRvLdH'` |
| `'9k9v AU-cf'` | `'-cf'` | `'k9v AU-cf'` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 35, `main_50:string/take_last_three:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return text[1:]
```

Passed 11 of 100 cases; 11 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 'a-b'` | `'a-b'` | `'-b'` |
| `Example 2: 'hello'` | `'llo'` | `'ello'` |
| `Example 3: '   '` | `'   '` | `'  '` |
| `Example 4: 'aba'` | `'aba'` | `'ba'` |
| `Example 5: 'ab'` | `'ab'` | `'b'` |
| `Example 6: ' '` | `' '` | `''` |
| `Example 7: 'hello world'` | `'rld'` | `'ello world'` |
| `Example 8: 'A'` | `'A'` | `''` |
| `Example 9: 'aA'` | `'aA'` | `'A'` |
| `Example 10: 'a'` | `'a'` | `''` |

**Failed unseen cases** (first 5 of 79):

| Input | Expected | Model's code returned |
|---|---|---|
| `'123'` | `'123'` | `'23'` |
| `'bXROc35M9C3F'` | `'C3F'` | `'XROc35M9C3F'` |
| `'12345'` | `'345'` | `'2345'` |
| `'I_AN5djRvLdH'` | `'LdH'` | `'_AN5djRvLdH'` |
| `'9k9v AU-cf'` | `'-cf'` | `'k9v AU-cf'` |

## logic/nor_result

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns the negation of either_true.',
)
def nor_result(a: bool, b: bool) -> bool:
    return not (a or b)
```

**Examples, in the order delivered**

```text
1. ((True, True), False)
2. ((False, False), True)
3. ((True, False), False)
4. ((False, True), False)
5. ((True, True), False)
6. ((False, False), True)
7. ((True, False), False)
8. ((False, True), False)
9. ((True, True), False)
10. ((False, False), True)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 37, `main_50:logic/nor_result:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return not (a and b)
```

Passed 2 of 4 cases; 0 of 0 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 3: True, False` | `False` | `True` |
| `Example 4: False, True` | `False` | `True` |
| `Example 7: True, False` | `False` | `True` |
| `Example 8: False, True` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 38, `main_50:logic/nor_result:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return not (a and b)
```

Passed 2 of 4 cases; 0 of 0 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 3: True, False` | `False` | `True` |
| `Example 4: False, True` | `False` | `True` |
| `Example 7: True, False` | `False` | `True` |
| `Example 8: False, True` | `False` | `True` |

## logic/a_requires_b

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when a being True requires b to be True.',
)
def a_requires_b(a: bool, b: bool) -> bool:
    if a and not b:
        return False
    return True
```

**Examples, in the order delivered**

```text
1. ((True, True), True)
2. ((True, False), False)
3. ((False, True), True)
4. ((False, False), True)
5. ((True, True), True)
6. ((True, False), False)
7. ((False, True), True)
8. ((False, False), True)
9. ((True, True), True)
10. ((True, False), False)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 40, `main_50:logic/a_requires_b:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 1 of 4 cases; 0 of 0 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: True, True` | `True` | `False` |
| `Example 2: True, False` | `False` | `True` |
| `Example 4: False, False` | `True` | `False` |
| `Example 5: True, True` | `True` | `False` |
| `Example 6: True, False` | `False` | `True` |
| `Example 8: False, False` | `True` | `False` |
| `Example 9: True, True` | `True` | `False` |
| `Example 10: True, False` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 39, `main_50:logic/a_requires_b:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 1 of 4 cases; 0 of 0 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: True, True` | `True` | `False` |
| `Example 2: True, False` | `False` | `True` |
| `Example 4: False, False` | `True` | `False` |
| `Example 5: True, True` | `True` | `False` |
| `Example 6: True, False` | `False` | `True` |
| `Example 8: False, False` | `True` | `False` |
| `Example 9: True, True` | `True` | `False` |
| `Example 10: True, False` | `False` | `True` |

## string/rot13_lowercase_only

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Applies ROT13 to lowercase letters only.',
)
def rot13_lowercase_only(text: str) -> str:
    result = ''
    for ch in text:
        if 'a' <= ch <= 'z':
            result += chr((ord(ch) - 97 + 13) % 26 + 97)
        else:
            result += ch
    return result
```

**Examples, in the order delivered**

```text
1. ('   ', '   ')
2. ('a-b', 'n-o')
3. ('a', 'n')
4. ('aba', 'non')
5. (' ', ' ')
6. ('A', 'A')
7. ('123', '123')
8. ('', '')
9. ('aA', 'nA')
10. ('hello', 'uryyb')
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 41, `main_50:string/rot13_lowercase_only:upfront:1`

**Submitted code**

```python
def solution(text):
    return ''.join(chr(ord(c) + 13) if 'a' <= c <= 'z' or 'A' <= c <= 'Z' else c for c in text)
```

Passed 16 of 100 cases; 9 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 6: 'A'` | `'A'` | `'N'` |
| `Example 9: 'aA'` | `'nA'` | `'nN'` |
| `Example 10: 'hello'` | `'uryyb'` | `'uryy\|'` |

**Failed unseen cases** (first 5 of 81):

| Input | Expected | Model's code returned |
|---|---|---|
| `'hello world'` | `'uryyb jbeyq'` | `'uryy\| \x84\|\x7fyq'` |
| `'_kM'` | `'_xM'` | `'_xZ'` |
| `'ts'` | `'gf'` | `'\x81\x80'` |
| `'4X9E_-5xpa'` | `'4X9E_-5kcn'` | `'4e9R_-5\x85}n'` |
| `'7--o'` | `'7--b'` | `'7--\|'` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 42, `main_50:string/rot13_lowercase_only:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return ''.join(chr((ord(c) - ord('a') + 13) % 26 + ord('a')) if 'a' <= c <= 'z' else chr((ord(c) - ord('A') + 13) % 26 + ord('A')) if 'A' <= c <= 'Z' else c for c in text)
```

Passed 23 of 100 cases; 15 of 90 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 6: 'A'` | `'A'` | `'N'` |
| `Example 9: 'aA'` | `'nA'` | `'nN'` |

**Failed unseen cases** (first 5 of 75):

| Input | Expected | Model's code returned |
|---|---|---|
| `'_kM'` | `'_xM'` | `'_xZ'` |
| `'4X9E_-5xpa'` | `'4X9E_-5kcn'` | `'4K9R_-5kcn'` |
| `'xts-A4gI_'` | `'kgf-A4tI_'` | `'kgf-N4tV_'` |
| `'-Pmduqb3st'` | `'-Pzqhdo3fg'` | `'-Czqhdo3fg'` |
| `'Mt'` | `'Mg'` | `'Zg'` |

## string/keep_whitespace_only

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Keeps only whitespace characters.',
)
def keep_whitespace_only(text: str) -> str:
    return ''.join(ch for ch in text if ch.isspace())
```

**Examples, in the order delivered**

```text
1. ('a', '')
2. ('aA', '')
3. ('   ', '   ')
4. ('a-b', '')
5. ('aba', '')
6. ('hello', '')
7. ('ab', '')
8. ('hello world', ' ')
9. ('', '')
10. ('A', '')
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 44, `main_50:string/keep_whitespace_only:upfront:1`

**Submitted code**

```python
def solution(text):
    return ''.join(filter(str.isalpha, text))
```

Passed 4 of 100 cases; 3 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 'a'` | `''` | `'a'` |
| `Example 2: 'aA'` | `''` | `'aA'` |
| `Example 3: '   '` | `'   '` | `''` |
| `Example 4: 'a-b'` | `''` | `'ab'` |
| `Example 5: 'aba'` | `''` | `'aba'` |
| `Example 6: 'hello'` | `''` | `'hello'` |
| `Example 7: 'ab'` | `''` | `'ab'` |
| `Example 8: 'hello world'` | `' '` | `'helloworld'` |
| `Example 10: 'A'` | `''` | `'A'` |

**Failed unseen cases** (first 5 of 87):

| Input | Expected | Model's code returned |
|---|---|---|
| `' '` | `' '` | `''` |
| `'1Z3utnz'` | `''` | `'Zutnz'` |
| `'lF_TFCkej1'` | `''` | `'lFTFCkej'` |
| `'ti6'` | `''` | `'ti'` |
| `'o-'` | `''` | `'o'` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 43, `main_50:string/keep_whitespace_only:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return ''.join(filter(lambda x: x.isalpha() and x.islower(), text))
```

Passed 6 of 100 cases; 4 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 'a'` | `''` | `'a'` |
| `Example 2: 'aA'` | `''` | `'a'` |
| `Example 3: '   '` | `'   '` | `''` |
| `Example 4: 'a-b'` | `''` | `'ab'` |
| `Example 5: 'aba'` | `''` | `'aba'` |
| `Example 6: 'hello'` | `''` | `'hello'` |
| `Example 7: 'ab'` | `''` | `'ab'` |
| `Example 8: 'hello world'` | `' '` | `'helloworld'` |

**Failed unseen cases** (first 5 of 86):

| Input | Expected | Model's code returned |
|---|---|---|
| `' '` | `' '` | `''` |
| `'1Z3utnz'` | `''` | `'utnz'` |
| `'lF_TFCkej1'` | `''` | `'lkej'` |
| `'ti6'` | `''` | `'ti'` |
| `'o-'` | `''` | `'o'` |

## list/sum_mod_three

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of each value modulo three.',
)
def sum_mod_three(items: List[int]) -> int:
    return sum(x % 3 for x in items)
```

**Examples, in the order delivered**

```text
1. ([-1, 0, 1], 3)
2. ([5, -5, 5], 5)
3. ([1, 1], 2)
4. ([0], 0)
5. ([7], 1)
6. ([2, 1], 3)
7. ([], 0)
8. ([3, 2, 1], 3)
9. ([1, 2, 3], 3)
10. ([1, 10, -10], 4)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 45, `main_50:list/sum_mod_three:upfront:1`

**Submitted code**

```python
def solution(items):
    return len(items)
```

Passed 29 of 100 cases; 23 of 90 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [5, -5, 5]` | `5` | `3` |
| `Example 4: [0]` | `0` | `1` |
| `Example 6: [2, 1]` | `3` | `2` |
| `Example 10: [1, 10, -10]` | `4` | `3` |

**Failed unseen cases** (first 5 of 67):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-2, -40]` | `3` | `2` |
| `[-10]` | `2` | `1` |
| `[-22, 1, -10, -2]` | `6` | `4` |
| `[-2, 0, 2, -10]` | `5` | `4` |
| `[-2, -10]` | `3` | `2` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 46, `main_50:list/sum_mod_three:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return len(items)
```

Passed 29 of 100 cases; 23 of 90 unseen.

**Contradicted by 4 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [5, -5, 5]` | `5` | `3` |
| `Example 4: [0]` | `0` | `1` |
| `Example 6: [2, 1]` | `3` | `2` |
| `Example 10: [1, 10, -10]` | `4` | `3` |

**Failed unseen cases** (first 5 of 67):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-2, -40]` | `3` | `2` |
| `[-10]` | `2` | `1` |
| `[-22, 1, -10, -2]` | `6` | `4` |
| `[-2, 0, 2, -10]` | `5` | `4` |
| `[-2, -10]` | `3` | `2` |

## two_numbers/absolute_sum_minus_absolute_difference

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the absolute sum minus the absolute difference.',
)
def absolute_sum_minus_absolute_difference(a: int, b: int) -> int:
    return abs(a + b) - abs(a - b)
```

**Examples, in the order delivered**

```text
1. ((-1000, 1), -2)
2. ((0, -2), 0)
3. ((2, 2), 4)
4. ((-1, 1), -2)
5. ((-1000, -99), 198)
6. ((1, 1000), 2)
7. ((-10, 0), 0)
8. ((0, 1), 0)
9. ((-99, 1000), -198)
10. ((0, -99), 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 48, `main_50:two_numbers/absolute_sum_minus_absolute_difference:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return (a + b) % 2
```

Passed 11 of 100 cases; 9 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -1000, 1` | `-2` | `1` |
| `Example 3: 2, 2` | `4` | `0` |
| `Example 4: -1, 1` | `-2` | `0` |
| `Example 5: -1000, -99` | `198` | `1` |
| `Example 6: 1, 1000` | `2` | `1` |
| `Example 8: 0, 1` | `0` | `1` |
| `Example 9: -99, 1000` | `-198` | `1` |
| `Example 10: 0, -99` | `0` | `1` |

**Failed unseen cases** (first 5 of 81):

| Input | Expected | Model's code returned |
|---|---|---|
| `2, -1000` | `-4` | `0` |
| `-99, -10` | `20` | `1` |
| `2, 99` | `4` | `1` |
| `1000, -2` | `-4` | `0` |
| `0, -1` | `0` | `1` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 47, `main_50:two_numbers/absolute_sum_minus_absolute_difference:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a + b
```

Passed 4 of 100 cases; 3 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -1000, 1` | `-2` | `-999` |
| `Example 2: 0, -2` | `0` | `-2` |
| `Example 4: -1, 1` | `-2` | `0` |
| `Example 5: -1000, -99` | `198` | `-1099` |
| `Example 6: 1, 1000` | `2` | `1001` |
| `Example 7: -10, 0` | `0` | `-10` |
| `Example 8: 0, 1` | `0` | `1` |
| `Example 9: -99, 1000` | `-198` | `901` |
| `Example 10: 0, -99` | `0` | `-99` |

**Failed unseen cases** (first 5 of 87):

| Input | Expected | Model's code returned |
|---|---|---|
| `2, -1000` | `-4` | `-998` |
| `-99, -10` | `20` | `-109` |
| `2, 99` | `4` | `101` |
| `1000, -2` | `-4` | `998` |
| `0, -1` | `0` | `-1` |

## numbers/integer_average_with_ten

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the floor average of the input and ten.',
)
def integer_average_with_ten(x: int) -> int:
    return (x + 10) // 2
```

**Examples, in the order delivered**

```text
1. (1000, 505)
2. (1, 5)
3. (99, 54)
4. (-2, 4)
5. (0, 5)
6. (-1, 4)
7. (-1000, -495)
8. (10, 10)
9. (2, 6)
10. (-10, 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 49, `main_50:numbers/integer_average_with_ten:upfront:1`

**Submitted code**

```python
def solution(x):
    return (x * (x + 1)) // 2
```

Passed 2 of 100 cases; 2 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1000` | `505` | `500500` |
| `Example 2: 1` | `5` | `1` |
| `Example 3: 99` | `54` | `4950` |
| `Example 4: -2` | `4` | `1` |
| `Example 5: 0` | `5` | `0` |
| `Example 6: -1` | `4` | `0` |
| `Example 7: -1000` | `-495` | `499500` |
| `Example 8: 10` | `10` | `55` |
| `Example 9: 2` | `6` | `3` |
| `Example 10: -10` | `0` | `45` |

**Failed unseen cases** (first 5 of 88):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99` | `-45` | `4851` |
| `31` | `20` | `496` |
| `6` | `8` | `21` |
| `5` | `7` | `15` |
| `13` | `11` | `91` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 50, `main_50:numbers/integer_average_with_ten:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return (x + abs(x)) // 2
```

Passed 4 of 100 cases; 2 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1000` | `505` | `1000` |
| `Example 2: 1` | `5` | `1` |
| `Example 3: 99` | `54` | `99` |
| `Example 4: -2` | `4` | `0` |
| `Example 5: 0` | `5` | `0` |
| `Example 6: -1` | `4` | `0` |
| `Example 7: -1000` | `-495` | `0` |
| `Example 9: 2` | `6` | `2` |

**Failed unseen cases** (first 5 of 88):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99` | `-45` | `0` |
| `31` | `20` | `31` |
| `6` | `8` | `6` |
| `5` | `7` | `5` |
| `13` | `11` | `13` |

## logic/all_or_none

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when both inputs match, either all True or all False.',
)
def all_or_none(a: bool, b: bool) -> bool:
    return all((a, b)) or not any((a, b))
```

**Examples, in the order delivered**

```text
1. ((False, False), True)
2. ((True, True), True)
3. ((False, True), False)
4. ((True, False), False)
5. ((False, False), True)
6. ((True, True), True)
7. ((False, True), False)
8. ((True, False), False)
9. ((False, False), True)
10. ((True, True), True)
```

### Upfront: pass

Source: `episodes.jsonl` line 52, `main_50:logic/all_or_none:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a == b
```

Passed 4 of 4 cases; 0 of 0 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 51, `main_50:logic/all_or_none:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a == b
```

Passed 4 of 4 cases; 0 of 0 unseen.

## string/hex_code_points

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Returns space-separated hexadecimal code points for each character.',
)
def hex_code_points(text: str) -> str:
    return ' '.join(format(ord(ch), 'x') for ch in text)
```

**Examples, in the order delivered**

```text
1. ('   ', '20 20 20')
2. ('ab', '61 62')
3. ('a-b', '61 2d 62')
4. ('aA', '61 41')
5. ('123', '31 32 33')
6. ('hello world', '68 65 6c 6c 6f 20 77 6f 72 6c 64')
7. ('', '')
8. ('a', '61')
9. ('hello', '68 65 6c 6c 6f')
10. ('A', '41')
```

### Upfront: pass

Source: `episodes.jsonl` line 53, `main_50:string/hex_code_points:upfront:1`

**Submitted code**

```python
def solution(text):
    return ' '.join(f'{ord(char):02x}' for char in text)
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 54, `main_50:string/hex_code_points:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return ' '.join(f'{ord(c):02x}' for c in text)
```

Passed 100 of 100 cases; 90 of 90 unseen.

## logic/difference_negative

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when a is False and b is True via integer difference.',
)
def difference_negative(a: bool, b: bool) -> bool:
    return int(a) - int(b) < 0
```

**Examples, in the order delivered**

```text
1. ((False, True), True)
2. ((True, False), False)
3. ((True, True), False)
4. ((False, False), False)
5. ((False, True), True)
6. ((True, False), False)
7. ((True, True), False)
8. ((False, False), False)
9. ((False, True), True)
10. ((True, False), False)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 56, `main_50:logic/difference_negative:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 3 of 4 cases; 0 of 0 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: True, False` | `False` | `True` |
| `Example 6: True, False` | `False` | `True` |
| `Example 10: True, False` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 55, `main_50:logic/difference_negative:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return not (a and b)
```

Passed 2 of 4 cases; 0 of 0 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: True, False` | `False` | `True` |
| `Example 4: False, False` | `False` | `True` |
| `Example 6: True, False` | `False` | `True` |
| `Example 8: False, False` | `False` | `True` |
| `Example 10: True, False` | `False` | `True` |

## two_numbers/last_digit_sum

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the sum of the last decimal digits ignoring signs.',
)
def last_digit_sum(a: int, b: int) -> int:
    return abs(a) % 10 + abs(b) % 10
```

**Examples, in the order delivered**

```text
1. ((99, 1000), 9)
2. ((-99, 0), 9)
3. ((2, -2), 4)
4. ((-1000, -1000), 0)
5. ((-1000, 2), 2)
6. ((-1, 10), 1)
7. ((-2, 99), 11)
8. ((0, -99), 9)
9. ((-1, 0), 1)
10. ((1000, 99), 9)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 57, `main_50:two_numbers/last_digit_sum:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return abs(a - b) % 10
```

Passed 58 of 100 cases; 51 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 99, 1000` | `9` | `1` |
| `Example 7: -2, 99` | `11` | `1` |
| `Example 10: 1000, 99` | `9` | `1` |

**Failed unseen cases** (first 5 of 39):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99, -1000` | `9` | `1` |
| `-99, 1` | `10` | `0` |
| `-2, -1` | `3` | `1` |
| `-99, -2` | `11` | `7` |
| `2, 99` | `11` | `7` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 58, `main_50:two_numbers/last_digit_sum:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return abs(a - b) % 10
```

Passed 58 of 100 cases; 51 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 99, 1000` | `9` | `1` |
| `Example 7: -2, 99` | `11` | `1` |
| `Example 10: 1000, 99` | `9` | `1` |

**Failed unseen cases** (first 5 of 39):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99, -1000` | `9` | `1` |
| `-99, 1` | `10` | `0` |
| `-2, -1` | `3` | `1` |
| `-99, -2` | `11` | `7` |
| `2, 99` | `11` | `7` |

## numbers/difference_from_reversed_absolute

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Subtracts the reversal of the absolute decimal digits from the input.',
)
def difference_from_reversed_absolute(x: int) -> int:
    return x - int(str(abs(x))[::-1])
```

**Examples, in the order delivered**

```text
1. (-10, -11)
2. (0, 0)
3. (-2, -4)
4. (-99, -198)
5. (99, 0)
6. (10, 9)
7. (1000, 999)
8. (2, 0)
9. (-1, -2)
10. (1, 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 60, `main_50:numbers/difference_from_reversed_absolute:upfront:1`

**Submitted code**

```python
def solution(x):
    return x - 1
```

Passed 6 of 100 cases; 1 of 90 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: 0` | `0` | `-1` |
| `Example 3: -2` | `-4` | `-3` |
| `Example 4: -99` | `-198` | `-100` |
| `Example 5: 99` | `0` | `98` |
| `Example 8: 2` | `0` | `1` |

**Failed unseen cases** (first 5 of 89):

| Input | Expected | Model's code returned |
|---|---|---|
| `-49` | `-143` | `-50` |
| `-25` | `-77` | `-26` |
| `14` | `-27` | `13` |
| `-37` | `-110` | `-38` |
| `-7` | `-14` | `-8` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 59, `main_50:numbers/difference_from_reversed_absolute:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return x - 1
```

Passed 6 of 100 cases; 1 of 90 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: 0` | `0` | `-1` |
| `Example 3: -2` | `-4` | `-3` |
| `Example 4: -99` | `-198` | `-100` |
| `Example 5: 99` | `0` | `98` |
| `Example 8: 2` | `0` | `1` |

**Failed unseen cases** (first 5 of 89):

| Input | Expected | Model's code returned |
|---|---|---|
| `-49` | `-143` | `-50` |
| `-25` | `-77` | `-26` |
| `14` | `-27` | `13` |
| `-37` | `-110` | `-38` |
| `-7` | `-14` | `-8` |

## logic/both_are_true_identity

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when both inputs are exactly True.',
)
def both_are_true_identity(a: bool, b: bool) -> bool:
    return a is True and b is True
```

**Examples, in the order delivered**

```text
1. ((False, True), False)
2. ((True, False), False)
3. ((True, True), True)
4. ((False, False), False)
5. ((False, True), False)
6. ((True, False), False)
7. ((True, True), True)
8. ((False, False), False)
9. ((False, True), False)
10. ((True, False), False)
```

### Upfront: pass

Source: `episodes.jsonl` line 61, `main_50:logic/both_are_true_identity:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a and b
```

Passed 4 of 4 cases; 0 of 0 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 62, `main_50:logic/both_are_true_identity:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a and b
```

Passed 4 of 4 cases; 0 of 0 unseen.

## logic/b_without_a

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when b is True and a is False.',
)
def b_without_a(a: bool, b: bool) -> bool:
    return b and (not a)
```

**Examples, in the order delivered**

```text
1. ((True, False), False)
2. ((True, True), False)
3. ((False, True), True)
4. ((False, False), False)
5. ((True, False), False)
6. ((True, True), False)
7. ((False, True), True)
8. ((False, False), False)
9. ((True, False), False)
10. ((True, True), False)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 64, `main_50:logic/b_without_a:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a and not b
```

Passed 2 of 4 cases; 0 of 0 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: True, False` | `False` | `True` |
| `Example 3: False, True` | `True` | `False` |
| `Example 5: True, False` | `False` | `True` |
| `Example 7: False, True` | `True` | `False` |
| `Example 9: True, False` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 63, `main_50:logic/b_without_a:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return not (a and b)
```

Passed 2 of 4 cases; 0 of 0 unseen.

**Contradicted by 5 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: True, False` | `False` | `True` |
| `Example 4: False, False` | `False` | `True` |
| `Example 5: True, False` | `False` | `True` |
| `Example 8: False, False` | `False` | `True` |
| `Example 9: True, False` | `False` | `True` |

## two_numbers/manhattan_to_pair

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the Manhattan distance from the origin to the point (a, b).',
)
def manhattan_to_pair(a: int, b: int) -> int:
    return abs(a) + abs(b)
```

**Examples, in the order delivered**

```text
1. ((1, -10), 11)
2. ((0, 1000), 1000)
3. ((1000, 2), 1002)
4. ((-1000, -99), 1099)
5. ((-1, 1000), 1001)
6. ((-99, 0), 99)
7. ((0, 1), 1)
8. ((10, -1000), 1010)
9. ((0, 0), 0)
10. ((-1, -99), 100)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 65, `main_50:two_numbers/manhattan_to_pair:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return abs(a + b)
```

Passed 60 of 100 cases; 53 of 90 unseen.

**Contradicted by 3 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1, -10` | `11` | `9` |
| `Example 5: -1, 1000` | `1001` | `999` |
| `Example 8: 10, -1000` | `1010` | `990` |

**Failed unseen cases** (first 5 of 37):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10, 99` | `109` | `89` |
| `10, -1` | `11` | `9` |
| `-99, 1000` | `1099` | `901` |
| `-99, 99` | `198` | `0` |
| `99, -10` | `109` | `89` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 66, `main_50:two_numbers/manhattan_to_pair:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a + b
```

Passed 29 of 100 cases; 25 of 90 unseen.

**Contradicted by 6 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1, -10` | `11` | `-9` |
| `Example 4: -1000, -99` | `1099` | `-1099` |
| `Example 5: -1, 1000` | `1001` | `999` |
| `Example 6: -99, 0` | `99` | `-99` |
| `Example 8: 10, -1000` | `1010` | `-990` |
| `Example 10: -1, -99` | `100` | `-100` |

**Failed unseen cases** (first 5 of 65):

| Input | Expected | Model's code returned |
|---|---|---|
| `-2, -99` | `101` | `-101` |
| `-10, 99` | `109` | `89` |
| `10, -1` | `11` | `9` |
| `-99, 1000` | `1099` | `901` |
| `-99, 99` | `198` | `0` |

## two_numbers/zero_if_opposite_else_product

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns zero when the integers are opposites, otherwise their product.',
)
def zero_if_opposite_else_product(a: int, b: int) -> int:
    return 0 if a == -b else a * b
```

**Examples, in the order delivered**

```text
1. ((-10, 10), 0)
2. ((2, -1), -2)
3. ((-10, 1000), -10000)
4. ((-2, -99), 198)
5. ((-2, -10), 20)
6. ((1000, 0), 0)
7. ((2, -1000), -2000)
8. ((0, 99), 0)
9. ((-1, -1), 1)
10. ((10, -1), -10)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 68, `main_50:two_numbers/zero_if_opposite_else_product:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a * b
```

Passed 95 of 100 cases; 86 of 90 unseen.

**Contradicted by 1 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -10, 10` | `0` | `-100` |

**Failed unseen cases** (first 4 of 4):

| Input | Expected | Model's code returned |
|---|---|---|
| `-1, 1` | `0` | `-1` |
| `10, -10` | `0` | `-100` |
| `2, -2` | `0` | `-4` |
| `-2, 2` | `0` | `-4` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 67, `main_50:two_numbers/zero_if_opposite_else_product:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a * b
```

Passed 95 of 100 cases; 86 of 90 unseen.

**Contradicted by 1 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -10, 10` | `0` | `-100` |

**Failed unseen cases** (first 4 of 4):

| Input | Expected | Model's code returned |
|---|---|---|
| `-1, 1` | `0` | `-1` |
| `10, -10` | `0` | `-100` |
| `2, -2` | `0` | `-4` |
| `-2, 2` | `0` | `-4` |

## string/strip_and_lowercase

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Trims outer whitespace and converts to lowercase.',
)
def strip_and_lowercase(text: str) -> str:
    return text.strip().lower()
```

**Examples, in the order delivered**

```text
1. ('aba', 'aba')
2. (' ', '')
3. ('', '')
4. ('123', '123')
5. ('aA', 'aa')
6. ('hello world', 'hello world')
7. ('A', 'a')
8. ('a', 'a')
9. ('   ', '')
10. ('ab', 'ab')
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 69, `main_50:string/strip_and_lowercase:upfront:1`

**Submitted code**

```python
def solution(text):
    return text.lower()
```

Passed 98 of 100 cases; 90 of 90 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: ' '` | `''` | `' '` |
| `Example 9: '   '` | `''` | `'   '` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 70, `main_50:string/strip_and_lowercase:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return text.lower()
```

Passed 98 of 100 cases; 90 of 90 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: ' '` | `''` | `' '` |
| `Example 9: '   '` | `''` | `'   '` |

## numbers/absolute_modulus_gap_eleven

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the absolute difference between the input remainder mod eleven and five.',
)
def absolute_modulus_gap_eleven(x: int) -> int:
    return abs((x % 11) - 5)
```

**Examples, in the order delivered**

```text
1. (99, 5)
2. (1000, 5)
3. (10, 5)
4. (-2, 4)
5. (-1, 5)
6. (-1000, 4)
7. (0, 5)
8. (-99, 5)
9. (1, 4)
10. (-10, 4)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 72, `main_50:numbers/absolute_modulus_gap_eleven:upfront:1`

**Submitted code**

```python
def solution(x):
    return (abs(x) + 4) // 5
```

Passed 10 of 100 cases; 10 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 99` | `5` | `20` |
| `Example 2: 1000` | `5` | `200` |
| `Example 3: 10` | `5` | `2` |
| `Example 4: -2` | `4` | `1` |
| `Example 5: -1` | `5` | `1` |
| `Example 6: -1000` | `4` | `200` |
| `Example 7: 0` | `5` | `0` |
| `Example 8: -99` | `5` | `20` |
| `Example 9: 1` | `4` | `1` |
| `Example 10: -10` | `4` | `2` |

**Failed unseen cases** (first 5 of 80):

| Input | Expected | Model's code returned |
|---|---|---|
| `2` | `3` | `1` |
| `-50` | `0` | `10` |
| `11` | `5` | `3` |
| `-30` | `2` | `6` |
| `23` | `4` | `5` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 71, `main_50:numbers/absolute_modulus_gap_eleven:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return 5 if x % 2 == 0 else 4
```

Passed 17 of 100 cases; 13 of 90 unseen.

**Contradicted by 6 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 99` | `5` | `4` |
| `Example 4: -2` | `4` | `5` |
| `Example 5: -1` | `5` | `4` |
| `Example 6: -1000` | `4` | `5` |
| `Example 8: -99` | `5` | `4` |
| `Example 10: -10` | `4` | `5` |

**Failed unseen cases** (first 5 of 77):

| Input | Expected | Model's code returned |
|---|---|---|
| `2` | `3` | `5` |
| `-50` | `0` | `5` |
| `11` | `5` | `4` |
| `-30` | `2` | `5` |
| `43` | `5` | `4` |

## list/sum_neighbors_products

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of products of adjacent pairs.',
)
def sum_neighbors_products(items: List[int]) -> int:
    return sum(items[i] * items[i + 1] for i in range(len(items) - 1))
```

**Examples, in the order delivered**

```text
1. ([2, 1], 2)
2. ([1, 2, 3], 8)
3. ([0], 0)
4. ([5, -5, 5], -50)
5. ([-10], 0)
6. ([], 0)
7. ([1, 1], 1)
8. ([3, 2, 1], 8)
9. ([-1, 0, 1], 0)
10. ([-2, 0, 0], 0)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 73, `main_50:list/sum_neighbors_products:upfront:1`

**Submitted code**

```python
def solution(items):
    return sum(x * y for x, y in zip(items, reversed(items)))
```

Passed 8 of 100 cases; 5 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [2, 1]` | `2` | `4` |
| `Example 2: [1, 2, 3]` | `8` | `10` |
| `Example 4: [5, -5, 5]` | `-50` | `75` |
| `Example 5: [-10]` | `0` | `100` |
| `Example 7: [1, 1]` | `1` | `2` |
| `Example 8: [3, 2, 1]` | `8` | `10` |
| `Example 9: [-1, 0, 1]` | `0` | `-2` |

**Failed unseen cases** (first 5 of 85):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-2, 1, 1, -4, 1, -2]` | `-11` | `2` |
| `[-2, 10, -1]` | `-30` | `104` |
| `[-10, 10, -29, 2, 2]` | `-444` | `841` |
| `[29, 2]` | `58` | `116` |
| `[-2, 2, -2]` | `-8` | `12` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 74, `main_50:list/sum_neighbors_products:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return sum(x * y for x, y in zip(items, reversed(items)))
```

Passed 8 of 100 cases; 5 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: [2, 1]` | `2` | `4` |
| `Example 2: [1, 2, 3]` | `8` | `10` |
| `Example 4: [5, -5, 5]` | `-50` | `75` |
| `Example 5: [-10]` | `0` | `100` |
| `Example 7: [1, 1]` | `1` | `2` |
| `Example 8: [3, 2, 1]` | `8` | `10` |
| `Example 9: [-1, 0, 1]` | `0` | `-2` |

**Failed unseen cases** (first 5 of 85):

| Input | Expected | Model's code returned |
|---|---|---|
| `[-2, 1, 1, -4, 1, -2]` | `-11` | `2` |
| `[-2, 10, -1]` | `-30` | `104` |
| `[-10, 10, -29, 2, 2]` | `-444` | `841` |
| `[29, 2]` | `58` | `116` |
| `[-2, 2, -2]` | `-8` | `12` |

## list/sum_smaller_of_neighbors

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the sum of the smaller value from each adjacent pair.',
)
def sum_smaller_of_neighbors(items: List[int]) -> int:
    return sum(items[i] if items[i] < items[i + 1] else items[i + 1] for i in range(len(items) - 1))
```

**Examples, in the order delivered**

```text
1. ([0], 0)
2. ([1, 1], 1)
3. ([-2], 0)
4. ([5, -5, 5], -10)
5. ([2, 1], 1)
6. ([], 0)
7. ([3, 2, 1], 3)
8. ([-1, 0, 1], -1)
9. ([1, 2, 3], 3)
10. ([-9, 2, 0, 2, 1], -8)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 76, `main_50:list/sum_smaller_of_neighbors:upfront:1`

**Submitted code**

```python
def solution(items):
    return sum(items)
```

Passed 5 of 100 cases; 3 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [1, 1]` | `1` | `2` |
| `Example 3: [-2]` | `0` | `-2` |
| `Example 4: [5, -5, 5]` | `-10` | `5` |
| `Example 5: [2, 1]` | `1` | `3` |
| `Example 7: [3, 2, 1]` | `3` | `6` |
| `Example 8: [-1, 0, 1]` | `-1` | `0` |
| `Example 9: [1, 2, 3]` | `3` | `6` |
| `Example 10: [-9, 2, 0, 2, 1]` | `-8` | `-4` |

**Failed unseen cases** (first 5 of 87):

| Input | Expected | Model's code returned |
|---|---|---|
| `[5, 0, -10, 1]` | `-20` | `-4` |
| `[2, 2, -1, 23]` | `0` | `26` |
| `[-2, -10, 1, 10]` | `-19` | `-1` |
| `[10, 2, -1, -1]` | `0` | `10` |
| `[-10, -1]` | `-10` | `-11` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 75, `main_50:list/sum_smaller_of_neighbors:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return sum(items)
```

Passed 5 of 100 cases; 3 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: [1, 1]` | `1` | `2` |
| `Example 3: [-2]` | `0` | `-2` |
| `Example 4: [5, -5, 5]` | `-10` | `5` |
| `Example 5: [2, 1]` | `1` | `3` |
| `Example 7: [3, 2, 1]` | `3` | `6` |
| `Example 8: [-1, 0, 1]` | `-1` | `0` |
| `Example 9: [1, 2, 3]` | `3` | `6` |
| `Example 10: [-9, 2, 0, 2, 1]` | `-8` | `-4` |

**Failed unseen cases** (first 5 of 87):

| Input | Expected | Model's code returned |
|---|---|---|
| `[5, 0, -10, 1]` | `-20` | `-4` |
| `[2, 2, -1, 23]` | `0` | `26` |
| `[-2, -10, 1, 10]` | `-19` | `-1` |
| `[10, 2, -1, -1]` | `0` | `10` |
| `[-10, -1]` | `-10` | `-11` |

## list/count_distinct_values

Signature: `(items: List[int]) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LIST,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_list_to_int',
    hint='Returns the number of distinct integers in the list.',
)
def count_distinct_values(items: List[int]) -> int:
    return len(set(items))
```

**Examples, in the order delivered**

```text
1. ([2, 1], 2)
2. ([2], 1)
3. ([-1, 0, 1], 3)
4. ([3, 2, 1], 3)
5. ([1, 1], 1)
6. ([1, 2, 3], 3)
7. ([5, -5, 5], 2)
8. ([0], 1)
9. ([], 0)
10. ([-1], 1)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 77, `main_50:list/count_distinct_values:upfront:1`

**Submitted code**

```python
def solution(items):
    return len(items)
```

Passed 56 of 100 cases; 48 of 90 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 5: [1, 1]` | `1` | `2` |
| `Example 7: [5, -5, 5]` | `2` | `3` |

**Failed unseen cases** (first 5 of 42):

| Input | Expected | Model's code returned |
|---|---|---|
| `[0, 4, 0, -1]` | `3` | `4` |
| `[0, 10, 10]` | `2` | `3` |
| `[-26, -1, 1, 0, 0, 10]` | `5` | `6` |
| `[2, -10, 2]` | `2` | `3` |
| `[-1, -10, 2, 1, -2, -10]` | `5` | `6` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 78, `main_50:list/count_distinct_values:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(items):
    return len(items)
```

Passed 56 of 100 cases; 48 of 90 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 5: [1, 1]` | `1` | `2` |
| `Example 7: [5, -5, 5]` | `2` | `3` |

**Failed unseen cases** (first 5 of 42):

| Input | Expected | Model's code returned |
|---|---|---|
| `[0, 4, 0, -1]` | `3` | `4` |
| `[0, 10, 10]` | `2` | `3` |
| `[-26, -1, 1, 0, 0, 10]` | `5` | `6` |
| `[2, -10, 2]` | `2` | `3` |
| `[-1, -10, 2, 1, -2, -10]` | `5` | `6` |

## numbers/distance_from_square_of_three

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the absolute difference between the input and nine.',
)
def distance_from_square_of_three(x: int) -> int:
    return abs(x - 9)
```

**Examples, in the order delivered**

```text
1. (0, 9)
2. (1, 8)
3. (10, 1)
4. (-1, 10)
5. (-1000, 1009)
6. (-2, 11)
7. (1000, 991)
8. (2, 7)
9. (-10, 19)
10. (-99, 108)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 80, `main_50:numbers/distance_from_square_of_three:upfront:1`

**Submitted code**

```python
def solution(x):
    return 11 - x
```

Passed 1 of 100 cases; 0 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 0` | `9` | `11` |
| `Example 2: 1` | `8` | `10` |
| `Example 4: -1` | `10` | `12` |
| `Example 5: -1000` | `1009` | `1011` |
| `Example 6: -2` | `11` | `13` |
| `Example 7: 1000` | `991` | `-989` |
| `Example 8: 2` | `7` | `9` |
| `Example 9: -10` | `19` | `21` |
| `Example 10: -99` | `108` | `110` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `99` | `90` | `-88` |
| `48` | `39` | `-37` |
| `3` | `6` | `8` |
| `16` | `7` | `-5` |
| `20` | `11` | `-9` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 79, `main_50:numbers/distance_from_square_of_three:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return 10 - abs(x)
```

Passed 0 of 100 cases; 0 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 0` | `9` | `10` |
| `Example 2: 1` | `8` | `9` |
| `Example 3: 10` | `1` | `0` |
| `Example 4: -1` | `10` | `9` |
| `Example 5: -1000` | `1009` | `-990` |
| `Example 6: -2` | `11` | `8` |
| `Example 7: 1000` | `991` | `-990` |
| `Example 8: 2` | `7` | `8` |
| `Example 9: -10` | `19` | `0` |
| `Example 10: -99` | `108` | `-89` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `99` | `90` | `-89` |
| `48` | `39` | `-38` |
| `3` | `6` | `7` |
| `16` | `7` | `-6` |
| `20` | `11` | `-10` |

## two_numbers/sum_if_negative

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the sum of inputs that are negative.',
)
def sum_if_negative(a: int, b: int) -> int:
    return (a if a < 0 else 0) + (b if b < 0 else 0)
```

**Examples, in the order delivered**

```text
1. ((0, -2), -2)
2. ((-1, 99), -1)
3. ((10, -1000), -1000)
4. ((1, 99), 0)
5. ((1000, 99), 0)
6. ((1000, 0), 0)
7. ((-99, -10), -109)
8. ((1000, 10), 0)
9. ((1000, -99), -99)
10. ((-10, -10), -20)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 81, `main_50:two_numbers/sum_if_negative:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a + b
```

Passed 28 of 100 cases; 25 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: -1, 99` | `-1` | `98` |
| `Example 3: 10, -1000` | `-1000` | `-990` |
| `Example 4: 1, 99` | `0` | `100` |
| `Example 5: 1000, 99` | `0` | `1099` |
| `Example 6: 1000, 0` | `0` | `1000` |
| `Example 8: 1000, 10` | `0` | `1010` |
| `Example 9: 1000, -99` | `-99` | `901` |

**Failed unseen cases** (first 5 of 65):

| Input | Expected | Model's code returned |
|---|---|---|
| `1, 1` | `0` | `2` |
| `1, -1` | `-1` | `0` |
| `-99, 99` | `-99` | `0` |
| `-2, 1000` | `-2` | `998` |
| `1, 0` | `0` | `1` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 82, `main_50:two_numbers/sum_if_negative:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a + b
```

Passed 28 of 100 cases; 25 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: -1, 99` | `-1` | `98` |
| `Example 3: 10, -1000` | `-1000` | `-990` |
| `Example 4: 1, 99` | `0` | `100` |
| `Example 5: 1000, 99` | `0` | `1099` |
| `Example 6: 1000, 0` | `0` | `1000` |
| `Example 8: 1000, 10` | `0` | `1010` |
| `Example 9: 1000, -99` | `-99` | `901` |

**Failed unseen cases** (first 5 of 65):

| Input | Expected | Model's code returned |
|---|---|---|
| `1, 1` | `0` | `2` |
| `1, -1` | `-1` | `0` |
| `-99, 99` | `-99` | `0` |
| `-2, 1000` | `-2` | `998` |
| `1, 0` | `0` | `1` |

## numbers/max_with_negative_self

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the larger of the input and its negation.',
)
def max_with_negative_self(x: int) -> int:
    return max(x, -x)
```

**Examples, in the order delivered**

```text
1. (2, 2)
2. (-2, 2)
3. (1, 1)
4. (-10, 10)
5. (99, 99)
6. (-1, 1)
7. (0, 0)
8. (-99, 99)
9. (10, 10)
10. (-1000, 1000)
```

### Upfront: pass

Source: `episodes.jsonl` line 84, `main_50:numbers/max_with_negative_self:upfront:1`

**Submitted code**

```python
def solution(x):
    return abs(x)
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 83, `main_50:numbers/max_with_negative_self:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return abs(x)
```

Passed 100 of 100 cases; 90 of 90 unseen.

## two_numbers/triple_sum_minus_product

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns three times the sum minus the product.',
)
def triple_sum_minus_product(a: int, b: int) -> int:
    return 3 * (a + b) - a * b
```

**Examples, in the order delivered**

```text
1. ((-99, 10), 723)
2. ((-1, -99), -399)
3. ((-99, -2), -501)
4. ((-99, 2), -93)
5. ((-10, -1), -43)
6. ((-1, -1000), -4003)
7. ((1, 99), 201)
8. ((-1000, 2), -994)
9. ((2, -99), -93)
10. ((-99, -99), -10395)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 85, `main_50:two_numbers/triple_sum_minus_product:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return a * b
```

Passed 1 of 100 cases; 1 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -99, 10` | `723` | `-990` |
| `Example 2: -1, -99` | `-399` | `99` |
| `Example 3: -99, -2` | `-501` | `198` |
| `Example 4: -99, 2` | `-93` | `-198` |
| `Example 5: -10, -1` | `-43` | `10` |
| `Example 6: -1, -1000` | `-4003` | `1000` |
| `Example 7: 1, 99` | `201` | `99` |
| `Example 8: -1000, 2` | `-994` | `-2000` |
| `Example 9: 2, -99` | `-93` | `-198` |
| `Example 10: -99, -99` | `-10395` | `9801` |

**Failed unseen cases** (first 5 of 89):

| Input | Expected | Model's code returned |
|---|---|---|
| `-1, 99` | `393` | `-99` |
| `2, 0` | `6` | `0` |
| `1, -10` | `-17` | `-10` |
| `1, -1` | `1` | `-1` |
| `99, -1000` | `96297` | `-99000` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 86, `main_50:two_numbers/triple_sum_minus_product:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a * b + a + b
```

Passed 2 of 100 cases; 2 of 90 unseen.

**Contradicted by 10 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -99, 10` | `723` | `-1079` |
| `Example 2: -1, -99` | `-399` | `-1` |
| `Example 3: -99, -2` | `-501` | `97` |
| `Example 4: -99, 2` | `-93` | `-295` |
| `Example 5: -10, -1` | `-43` | `-1` |
| `Example 6: -1, -1000` | `-4003` | `-1` |
| `Example 7: 1, 99` | `201` | `199` |
| `Example 8: -1000, 2` | `-994` | `-2998` |
| `Example 9: 2, -99` | `-93` | `-295` |
| `Example 10: -99, -99` | `-10395` | `9603` |

**Failed unseen cases** (first 5 of 88):

| Input | Expected | Model's code returned |
|---|---|---|
| `-1, 99` | `393` | `-1` |
| `2, 0` | `6` | `2` |
| `1, -10` | `-17` | `-19` |
| `1, -1` | `1` | `-1` |
| `99, -1000` | `96297` | `-99901` |

## numbers/smallest_divisor_ge_two_abs

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns the smallest divisor of the absolute input that is at least two, or zero when none exists.',
)
def smallest_divisor_ge_two_abs(x: int) -> int:
    n = abs(x)
    if n < 2:
        return 0
    for i in range(2, n + 1):
        if n % i == 0:
            return i
    return 0
```

**Examples, in the order delivered**

```text
1. (-1, 0)
2. (1000, 2)
3. (1, 0)
4. (-2, 2)
5. (99, 3)
6. (-1000, 2)
7. (-10, 2)
8. (2, 2)
9. (0, 0)
10. (10, 2)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 88, `main_50:numbers/smallest_divisor_ge_two_abs:upfront:1`

**Submitted code**

```python
def solution(x):
    return (x + abs(x)) // 2
```

Passed 16 of 100 cases; 13 of 90 unseen.

**Contradicted by 7 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 2: 1000` | `2` | `1000` |
| `Example 3: 1` | `0` | `1` |
| `Example 4: -2` | `2` | `0` |
| `Example 5: 99` | `3` | `99` |
| `Example 6: -1000` | `2` | `0` |
| `Example 7: -10` | `2` | `0` |
| `Example 10: 10` | `2` | `10` |

**Failed unseen cases** (first 5 of 77):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99` | `3` | `0` |
| `42` | `2` | `42` |
| `-46` | `2` | `0` |
| `-4` | `2` | `0` |
| `-49` | `7` | `0` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 87, `main_50:numbers/smallest_divisor_ge_two_abs:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return abs(x) % 2
```

Passed 1 of 100 cases; 0 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -1` | `0` | `1` |
| `Example 2: 1000` | `2` | `0` |
| `Example 3: 1` | `0` | `1` |
| `Example 4: -2` | `2` | `0` |
| `Example 5: 99` | `3` | `1` |
| `Example 6: -1000` | `2` | `0` |
| `Example 7: -10` | `2` | `0` |
| `Example 8: 2` | `2` | `0` |
| `Example 10: 10` | `2` | `0` |

**Failed unseen cases** (first 5 of 90):

| Input | Expected | Model's code returned |
|---|---|---|
| `-99` | `3` | `1` |
| `42` | `2` | `0` |
| `-46` | `2` | `0` |
| `-4` | `2` | `0` |
| `-49` | `7` | `1` |

## logic/second_is_majority

Signature: `(a: bool, b: bool) -> bool`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.LOGIC,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_bools_to_bool',
    hint='Returns True when b matches or exceeds a numerically.',
)
def second_is_majority(a: bool, b: bool) -> bool:
    return int(b) >= int(a)
```

**Examples, in the order delivered**

```text
1. ((True, True), True)
2. ((False, False), True)
3. ((True, False), False)
4. ((False, True), True)
5. ((True, True), True)
6. ((False, False), True)
7. ((True, False), False)
8. ((False, True), True)
9. ((True, True), True)
10. ((False, False), True)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 89, `main_50:logic/second_is_majority:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return True
```

Passed 3 of 4 cases; 0 of 0 unseen.

**Contradicted by 2 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 3: True, False` | `False` | `True` |
| `Example 7: True, False` | `False` | `True` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 90, `main_50:logic/second_is_majority:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return a != b
```

Passed 1 of 4 cases; 0 of 0 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: True, True` | `True` | `False` |
| `Example 2: False, False` | `True` | `False` |
| `Example 3: True, False` | `False` | `True` |
| `Example 5: True, True` | `True` | `False` |
| `Example 6: False, False` | `True` | `False` |
| `Example 7: True, False` | `False` | `True` |
| `Example 9: True, True` | `True` | `False` |
| `Example 10: False, False` | `True` | `False` |

## string/remove_whitespace

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Removes all whitespace characters.',
)
def remove_whitespace(text: str) -> str:
    return ''.join(ch for ch in text if not ch.isspace())
```

**Examples, in the order delivered**

```text
1. ('aA', 'aA')
2. ('', '')
3. ('ab', 'ab')
4. ('aba', 'aba')
5. ('a-b', 'a-b')
6. ('hello', 'hello')
7. ('123', '123')
8. (' ', '')
9. ('   ', '')
10. ('hello world', 'helloworld')
```

### Upfront: pass

Source: `episodes.jsonl` line 92, `main_50:string/remove_whitespace:upfront:1`

**Submitted code**

```python
def solution(text):
    return text.replace(" ", "")
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 91, `main_50:string/remove_whitespace:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return ''.join(text.split())
```

Passed 100 of 100 cases; 90 of 90 unseen.

## two_numbers/difference_squared

Signature: `(a: int, b: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.TWO_NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_two_ints_to_int',
    hint='Returns the square of the difference a - b.',
)
def difference_squared(a: int, b: int) -> int:
    d = a - b
    return d * d
```

**Examples, in the order delivered**

```text
1. ((-10, -99), 7921)
2. ((-99, 1), 10000)
3. ((-1, -10), 81)
4. ((2, -2), 16)
5. ((0, 2), 4)
6. ((1, 1000), 998001)
7. ((0, 1), 1)
8. ((-1, -99), 9604)
9. ((-2, -1000), 996004)
10. ((-10, 1000), 1020100)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 93, `main_50:two_numbers/difference_squared:upfront:1`

**Submitted code**

```python
def solution(a, b):
    return (a + b) ** 2
```

Passed 20 of 100 cases; 18 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -10, -99` | `7921` | `11881` |
| `Example 2: -99, 1` | `10000` | `9604` |
| `Example 3: -1, -10` | `81` | `121` |
| `Example 4: 2, -2` | `16` | `0` |
| `Example 6: 1, 1000` | `998001` | `1002001` |
| `Example 8: -1, -99` | `9604` | `10000` |
| `Example 9: -2, -1000` | `996004` | `1004004` |
| `Example 10: -10, 1000` | `1020100` | `980100` |

**Failed unseen cases** (first 5 of 72):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10, -1000` | `980100` | `1020100` |
| `10, 10` | `0` | `400` |
| `1, 10` | `81` | `121` |
| `-2, 1000` | `1004004` | `996004` |
| `-1, 1` | `4` | `0` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 94, `main_50:two_numbers/difference_squared:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(a, b):
    return (a + b) ** 2
```

Passed 20 of 100 cases; 18 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: -10, -99` | `7921` | `11881` |
| `Example 2: -99, 1` | `10000` | `9604` |
| `Example 3: -1, -10` | `81` | `121` |
| `Example 4: 2, -2` | `16` | `0` |
| `Example 6: 1, 1000` | `998001` | `1002001` |
| `Example 8: -1, -99` | `9604` | `10000` |
| `Example 9: -2, -1000` | `996004` | `1004004` |
| `Example 10: -10, 1000` | `1020100` | `980100` |

**Failed unseen cases** (first 5 of 72):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10, -1000` | `980100` | `1020100` |
| `10, 10` | `0` | `400` |
| `1, 10` | `81` | `121` |
| `-2, 1000` | `1004004` | `996004` |
| `-1, 1` | `4` | `0` |

## string/letters_only

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Keeps only alphabetic characters.',
)
def letters_only(text: str) -> str:
    return ''.join(ch for ch in text if ch.isalpha())
```

**Examples, in the order delivered**

```text
1. (' ', '')
2. ('   ', '')
3. ('a', 'a')
4. ('hello world', 'helloworld')
5. ('123', '')
6. ('ab', 'ab')
7. ('a-b', 'ab')
8. ('hello', 'hello')
9. ('aA', 'aA')
10. ('', '')
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 96, `main_50:string/letters_only:upfront:1`

**Submitted code**

```python
def solution(text):
    return ''.join(filter(str.isalnum, text))
```

Passed 49 of 100 cases; 40 of 90 unseen.

**Contradicted by 1 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 5: '123'` | `''` | `'123'` |

**Failed unseen cases** (first 5 of 50):

| Input | Expected | Model's code returned |
|---|---|---|
| `'h6H4lDJfvEN'` | `'hHlDJfvEN'` | `'h6H4lDJfvEN'` |
| `'7NlmtSo gy'` | `'NlmtSogy'` | `'7NlmtSogy'` |
| `'12345'` | `''` | `'12345'` |
| `'Trk8Ek0_'` | `'TrkEk'` | `'Trk8Ek0'` |
| `'yb0NzHpDU4'` | `'ybNzHpDU'` | `'yb0NzHpDU4'` |

### Sequential: pass

Source: `episodes.jsonl` line 95, `main_50:string/letters_only:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return ''.join(filter(str.isalpha, text))
```

Passed 100 of 100 cases; 90 of 90 unseen.

## numbers/times_four_mod_nine

Signature: `(x: int) -> int`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.NUMBERS,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_int_to_int',
    hint='Returns four times the input modulo nine.',
)
def times_four_mod_nine(x: int) -> int:
    return (4 * x) % 9
```

**Examples, in the order delivered**

```text
1. (1000, 4)
2. (-2, 1)
3. (10, 4)
4. (-1000, 5)
5. (-99, 0)
6. (0, 0)
7. (99, 0)
8. (2, 8)
9. (-1, 5)
10. (1, 4)
```

### Upfront: wrong_output

Source: `episodes.jsonl` line 97, `main_50:numbers/times_four_mod_nine:upfront:1`

**Submitted code**

```python
def solution(x):
    return (abs(x) - 1) // 9 + 1
```

Passed 12 of 100 cases; 10 of 90 unseen.

**Contradicted by 8 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1000` | `4` | `112` |
| `Example 3: 10` | `4` | `2` |
| `Example 4: -1000` | `5` | `112` |
| `Example 5: -99` | `0` | `11` |
| `Example 7: 99` | `0` | `11` |
| `Example 8: 2` | `8` | `1` |
| `Example 9: -1` | `5` | `1` |
| `Example 10: 1` | `4` | `1` |

**Failed unseen cases** (first 5 of 80):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10` | `5` | `2` |
| `45` | `0` | `5` |
| `5` | `2` | `1` |
| `-19` | `5` | `3` |
| `-16` | `8` | `2` |

### Sequential: wrong_output

Source: `episodes.jsonl` line 98, `main_50:numbers/times_four_mod_nine:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(x):
    return (abs(x) // 10) % 10
```

Passed 10 of 100 cases; 9 of 90 unseen.

**Contradicted by 9 example(s) the model had seen:**

| Input | Expected | Model's code returned |
|---|---|---|
| `Example 1: 1000` | `4` | `0` |
| `Example 2: -2` | `1` | `0` |
| `Example 3: 10` | `4` | `1` |
| `Example 4: -1000` | `5` | `0` |
| `Example 5: -99` | `0` | `9` |
| `Example 7: 99` | `0` | `9` |
| `Example 8: 2` | `8` | `0` |
| `Example 9: -1` | `5` | `0` |
| `Example 10: 1` | `4` | `0` |

**Failed unseen cases** (first 5 of 81):

| Input | Expected | Model's code returned |
|---|---|---|
| `-10` | `5` | `1` |
| `45` | `0` | `4` |
| `5` | `2` | `0` |
| `-19` | `5` | `1` |
| `-16` | `8` | `1` |

## string/prepend_hash

Signature: `(text: str) -> str`

**Hidden function** (never shown to the model)

```python
@register(
    category=Category.STRING,
    difficulty=Difficulty.MEDIUM,
    confusers=[],
    family_id='generated_str_to_str',
    hint='Adds a hash character to the start of the string.',
)
def prepend_hash(text: str) -> str:
    return '#' + text
```

**Examples, in the order delivered**

```text
1. ('hello world', '#hello world')
2. (' ', '# ')
3. ('A', '#A')
4. ('123', '#123')
5. ('aba', '#aba')
6. ('aA', '#aA')
7. ('', '#')
8. ('hello', '#hello')
9. ('a-b', '#a-b')
10. ('ab', '#ab')
```

### Upfront: pass

Source: `episodes.jsonl` line 100, `main_50:string/prepend_hash:upfront:1`

**Submitted code**

```python
def solution(text):
    return '#' + text
```

Passed 100 of 100 cases; 90 of 90 unseen.

### Sequential: pass

Source: `episodes.jsonl` line 99, `main_50:string/prepend_hash:sequential:1`

Intermediate turns: all `NEXT:`

**Submitted code**

```python
def solution(text):
    return '#' + text
```

Passed 100 of 100 cases; 90 of 90 unseen.

