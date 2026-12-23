# Pilot report: pilot

**Feasibility check only.** Five excluded, easier targets; nothing here is evidence about delivery effects.

- Model: `qwen2.5-coder:7b-instruct-q4_K_M`, digest `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`, Ollama 0.40.25
- Commit `3f306c6390e9a38864c331fc7ccf9badc2632b97` (uncommitted changes: False); manifest `3b931459fde6ce30`
- Eligible pairs: 5 of 5

## Feasibility

| Measure | Value |
|---|---|
| Model responses | 55 |
| Generation speed | 14.4 tokens/s |
| Prompt speed | 484 tokens/s |
| Total episode time | 1.2 min |
| Projected 25 pairs | 6 min |
| Projected 50 pairs | 12 min |
| Peak model memory | 5.5 GB |
| Swap after last episode | total = 5120.00M  used = 4094.62M  free = 1025.38M  (encrypted) |
| Truncated responses | 0 |
| Turns where context could overflow | 0 |
| Infrastructure errors | 0 |

## Protocol compliance

| Measure | upfront | sequential |
|---|---|---|
| episodes | 5 | 5 |
| outcomes | {'wrong_output': 2, 'pass': 3} | {'wrong_output': 2, 'pass': 3} |
| submitted | 5 | 5 |
| submitted strict format | 5 | 5 |
| protocol clean | 5 | 5 |
| continuation kinds | {} | {'ok': 45} |
| all items seen | 5 | 5 |
| code refuted by seen example | 2 | 2 |
| mean case agreement | 80.4% | 75.4% |
| median episode s | 4.667 | 9.161 |

## Outcomes (scorer check, not an efficacy result)

| Target | Unique inputs | Unseen cases | upfront | sequential |
|---|---|---|---|---|
| logic/implies | 4 | 0 | wrong_output | wrong_output |
| numbers/clamp_to_0_9 | 10 | 90 | wrong_output | wrong_output |
| string/uppercase_str | 10 | 90 | pass | pass |
| list/list_len | 10 | 90 | pass | pass |
| two_numbers/first_minus_second | 10 | 90 | pass | pass |

