# Function sampling: pilot_20

10 lists from `qwen2.5-coder:7b-instruct-q4_K_M`, 20 functions requested per list.

| List | Written | Counted | Valid by the paper's rules | Distinct | Distinct also in GPT5.4 list | Benchmark behaviours produced | Tokens | Minutes | Ended |
|---|---|---|---|---|---|---|---|---|---|
| int_to_int #0 | 18 | 13 | 12 | 13 | 4 | 1/10 | 470 | 0.7 | stop |
| two_ints_to_int #0 | 18 | 14 | 9 | 11 | 3 | 0/10 | 500 | 0.7 | stop |
| str_to_str #0 | 18 | 16 | 15 | 14 | 10 | 0/10 | 384 | 0.6 | stop |
| list_to_int #0 | 19 | 18 | 14 | 18 | 6 | 1/10 | 649 | 1.0 | stop |
| two_bools_to_bool #0 | 20 | 20 | 20 | 10 | 10 | 7/7 | 512 | 0.8 | stop |
| int_to_int #1 | 20 | 20 | 18 | 19 | 2 | 0/10 | 371 | 0.5 | stop |
| two_ints_to_int #1 | 17 | 15 | 11 | 15 | 6 | 0/10 | 370 | 0.6 | stop |
| str_to_str #1 | 20 | 19 | 19 | 18 | 8 | 0/10 | 526 | 0.9 | stop |
| list_to_int #1 | 19 | 13 | 6 | 13 | 4 | 0/10 | 553 | 0.9 | stop |
| two_bools_to_bool #1 | 17 | 14 | 10 | 9 | 9 | 5/7 | 361 | 0.6 | stop |

## int_to_int

29 distinct functions; 3 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 2 | `inc`, `func1` |
| 2 | 2 | `square`, `func5` |
| 2 | 2 | `cube`, `func16` |
| 1 | 2 | `func9`, `func10` |
| 1 | 1 | `func12` |
| 1 | 1 | `func6` |
| 1 | 1 | `func18` |
| 1 | 1 | `func20` |
| 1 | 1 | `func14` |
| 1 | 1 | `reverse_number` |
| 1 | 1 | `reverse_digits` |
| 1 | 1 | `fibonacci` |

## two_ints_to_int

16 distinct functions; 10 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 3 | `oroperation`, `bitwise_or_two`, `bitwise_or` |
| 2 | 3 | `andoperation`, `bitwise_and_two`, `bitwise_and` |
| 2 | 3 | `xoroperation`, `bitwise_xor_two`, `bitwise_xor` |
| 2 | 2 | `modulus`, `modulo` |
| 2 | 2 | `subtract` |
| 2 | 2 | `rightshift`, `right_shift` |
| 2 | 2 | `add` |
| 2 | 2 | `leftshift`, `left_shift` |
| 2 | 2 | `multiply` |
| 2 | 2 | `power` |
| 1 | 1 | `intdivide` |
| 1 | 1 | `min_value` |

## str_to_str

27 distinct functions; 5 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 3 | `lowercase_text`, `func2`, `func16` |
| 2 | 3 | `reverse_case`, `swap_case`, `func7` |
| 2 | 2 | `add_space_between_words`, `func10` |
| 2 | 2 | `capitalize_text`, `func1` |
| 2 | 2 | `reverse_text`, `func3` |
| 1 | 2 | `duplicate_text`, `concatenate_text` |
| 1 | 1 | `func12` |
| 1 | 1 | `func20` |
| 1 | 1 | `func6` |
| 1 | 1 | `func18` |
| 1 | 1 | `replace_spaces_with_hyphens` |
| 1 | 1 | `func9` |

## list_to_int

26 distinct functions; 5 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 2 | `min_of_items`, `min_integer` |
| 2 | 2 | `max_of_items`, `max_integer` |
| 2 | 2 | `sum_of_items`, `sum_integers` |
| 2 | 2 | `product_of_items`, `product_of_integers` |
| 2 | 2 | `count_of_items`, `length_of_list` |
| 1 | 1 | `sorted_list` |
| 1 | 1 | `sum_of_digits_of_items` |
| 1 | 1 | `mean_of_items` |
| 1 | 1 | `sum_of_even_items` |
| 1 | 1 | `sum_of_squares_of_items` |
| 1 | 1 | `reversed_list` |
| 1 | 1 | `product_of_odd_items` |

## two_bools_to_bool

12 distinct functions; 7 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 5 | `nor_func`, `p_nor_func`, `not_and_func`, `nor_gates` |
| 2 | 4 | `implies_func`, `p_or_func`, `p_implies_func`, `implies` |
| 2 | 4 | `xor_func`, `p_xor_func`, `p_xnor_func`, `xor_gates` |
| 2 | 4 | `xnor_func`, `not_xor_func`, `xnor_gates`, `equivalent` |
| 2 | 3 | `nand_func`, `not_or_func`, `nand_gates` |
| 2 | 3 | `or_func`, `not_nor_func`, `or_gates` |
| 2 | 3 | `and_func`, `and_gates`, `repeat` |
| 1 | 2 | `p_and_func`, `not_nand_func` |
| 1 | 2 | `always_false`, `zero` |
| 1 | 2 | `always_true`, `one` |
| 1 | 1 | `p_nand_func` |
| 1 | 1 | `not_implies_func` |
