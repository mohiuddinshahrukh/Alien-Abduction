# Function sampling: pilot

10 lists from `qwen2.5-coder:7b-instruct-q4_K_M`, 100 functions requested per list.

| List | Written | Counted | Valid by the paper's rules | Distinct | Distinct also in GPT5.4 list | Benchmark behaviours produced | Tokens | Minutes | Ended |
|---|---|---|---|---|---|---|---|---|---|
| int_to_int #0 | 100 | 100 | 100 | 100 | 5 | 0/10 | 1885 | 2.9 | stop |
| two_ints_to_int #0 | 77 | 18 | 12 | 16 | 6 | 0/10 | 4899 | 7.2 | stop |
| str_to_str #0 | 100 | 97 | 90 | 90 | 20 | 4/10 | 2254 | 3.4 | stop |
| list_to_int #0 | 9 | 9 | 5 | 9 | 4 | 0/10 | 540 | 0.8 | stop |
| two_bools_to_bool #0 | 116 | 9 | 9 | 9 | 9 | 5/7 | 5753 | 8.6 | stop |
| int_to_int #1 | 100 | 99 | 99 | 97 | 8 | 1/10 | 2259 | 3.3 | stop |
| two_ints_to_int #1 | 101 | 99 | 92 | 97 | 7 | 0/10 | 2528 | 3.7 | stop |
| str_to_str #1 | 101 | 101 | 100 | 90 | 23 | 2/10 | 2331 | 3.3 | stop |
| list_to_int #1 | 76 | 76 | 70 | 66 | 14 | 1/10 | 2873 | 4.3 | stop |
| two_bools_to_bool #1 | 100 | 100 | 100 | 16 | 16 | 7/7 | 2367 | 3.5 | stop |

## int_to_int

193 distinct functions; 4 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 2 | `func1`, `f1` |
| 2 | 2 | `func5`, `f4` |
| 2 | 2 | `func4`, `f5` |
| 2 | 2 | `func2`, `f3` |
| 1 | 2 | `f16`, `f17` |
| 1 | 2 | `f9`, `f10` |
| 1 | 1 | `f48` |
| 1 | 1 | `f47` |
| 1 | 1 | `func77` |
| 1 | 1 | `f94` |
| 1 | 1 | `func90` |
| 1 | 1 | `f97` |

## two_ints_to_int

104 distinct functions; 9 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 3 | `subtract`, `f_1`, `f_18` |
| 2 | 3 | `power`, `f_15` |
| 2 | 2 | `right_shift`, `f_13` |
| 2 | 2 | `add`, `f_0` |
| 2 | 2 | `or_op`, `f_10` |
| 2 | 2 | `and_op`, `f_9` |
| 2 | 2 | `left_shift`, `f_12` |
| 2 | 2 | `xor_op`, `f_11` |
| 2 | 2 | `multiply`, `f_2` |
| 1 | 2 | `f_19`, `f_20` |
| 1 | 2 | `greatest_common_divisor`, `gcd` |
| 1 | 1 | `f_5` |

## str_to_str

162 distinct functions; 18 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 10 | `function_45`, `function_46`, `function_47`, `function_48` |
| 2 | 3 | `function_1`, `func_0`, `func_38` |
| 2 | 3 | `function_22`, `func_10`, `func_43` |
| 2 | 3 | `function_24`, `func_12`, `func_42` |
| 2 | 3 | `function_26`, `func_11`, `func_41` |
| 2 | 2 | `function_14`, `func_71` |
| 2 | 2 | `function_7`, `func_7` |
| 2 | 2 | `function_21`, `func_9` |
| 2 | 2 | `function_3`, `func_2` |
| 2 | 2 | `function_41`, `func_21` |
| 2 | 2 | `function_6`, `func_3` |
| 2 | 2 | `function_19`, `func_46` |

## list_to_int

71 distinct functions; 4 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 3 | `sum_of_cubes`, `func22`, `func25` |
| 2 | 2 | `sum_of_squares`, `func7` |
| 2 | 2 | `sum_items`, `func1` |
| 2 | 2 | `length_items`, `func2` |
| 1 | 4 | `func17`, `func18`, `func30`, `func45` |
| 1 | 3 | `func13`, `func14`, `func15` |
| 1 | 3 | `func19`, `func31`, `func46` |
| 1 | 2 | `func35`, `func48` |
| 1 | 2 | `func41`, `func50` |
| 1 | 1 | `func40` |
| 1 | 1 | `func29` |
| 1 | 1 | `func76` |

## two_bools_to_bool

16 distinct functions; 9 in all 2 lists.

| In lists | Times written | Names used |
|---|---|---|
| 2 | 27 | `false_func`, `f15`, `f20`, `f28` |
| 2 | 14 | `nand_func`, `f9`, `f54`, `f55` |
| 2 | 4 | `true_func`, `f14`, `f26`, `f27` |
| 2 | 4 | `and_func`, `f1`, `f34`, `f35` |
| 2 | 3 | `implies_func`, `f42`, `f43` |
| 2 | 3 | `xor_func`, `f8`, `f11` |
| 2 | 3 | `or_func`, `f2`, `f40` |
| 2 | 3 | `equivalent_func`, `f7`, `f100` |
| 2 | 2 | `nor_func`, `f10` |
| 1 | 15 | `f13`, `f22`, `f23`, `f58` |
| 1 | 12 | `f24`, `f25`, `f60`, `f61` |
| 1 | 6 | `f5`, `f16`, `f18`, `f41` |
