# Pilot report: pilot_reasoning

**Feasibility check only.** Five excluded, easier targets; nothing here is evidence about delivery effects.

- Model: `qwen2.5-coder:7b-instruct-q4_K_M`, digest `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`, Ollama 0.40.25
- Commit `98042d8ccc4bc96ef62cb892d2c94e2b21edeec1` (uncommitted changes: False); manifest `ee32eabaeedd9572`
- Eligible pairs: 5 of 5

## Feasibility

| Measure | Value |
|---|---|
| Model responses | 55 |
| Generation speed | 11.2 tokens/s |
| Prompt speed (counts cached tokens) | 443 tokens/s |
| Total episode time | 2.9 min |
| Projected 25 pairs | 14 min |
| Projected 50 pairs | 29 min |
| Peak model memory | 5.5 GB |
| Swap after last episode | total = 5120.00M  used = 4448.69M  free = 671.31M  (encrypted) |
| Truncated responses | 0 |
| Turns where context could overflow | 0 |
| Infrastructure errors | 0 |

## Protocol compliance

| Measure | upfront | sequential |
|---|---|---|
| episodes | 5 | 5 |
| outcomes | {'wrong_output': 4, 'pass': 1} | {'wrong_output': 3, 'pass': 2} |
| submitted | 5 | 5 |
| submitted strict format | 5 | 5 |
| protocol clean | 5 | 5 |
| continuation kinds | {} | {'ok': 45} |
| all items seen | 5 | 5 |
| code refuted by seen example | 4 | 3 |
| mean case agreement | 51.4% | 67.0% |
| gave reasoning | 5 | 5 |
| mean reasoning words | 78.6 | 32.2 |
| median episode s | 11.578 | 13.868 |

## Outcomes (scorer check, not an efficacy result)

| Target | Unique inputs | Unseen cases | upfront | sequential |
|---|---|---|---|---|
| logic/implies | 4 | 0 | wrong_output | wrong_output |
| numbers/clamp_to_0_9 | 10 | 90 | wrong_output | wrong_output |
| string/uppercase_str | 10 | 90 | pass | pass |
| list/list_len | 10 | 90 | wrong_output | pass |
| two_numbers/first_minus_second | 10 | 90 | wrong_output | wrong_output |

