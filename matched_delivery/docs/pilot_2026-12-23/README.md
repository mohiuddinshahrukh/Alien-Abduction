# Pilot, 23 December 2026

Five excluded targets, both arms, run by the author on a MacBook Pro M1 (16 GB) from commit `3f306c6`.
Files here are unedited copies of the run folder, plus `traces.md`, generated later from the same ledger. **Feasibility data only; not evidence about delivery effects.**

## Result: the pipeline works

- 10 of 10 episodes completed; 55 responses; no infrastructure errors, no truncation, no possible context overflow.
- Protocol compliance was complete: 45 of 45 `NEXT:` turns and 10 of 10 final answers in strict format.
- Independent check: every logged prompt and evidence item equals the frozen manifest, and re-scoring all ten submissions with the unchanged `runner.py` reproduces every per-case result. The summary files rebuild byte for byte.
- Time: 74 s in total. Projection: about 6 min for 25 pairs and 12 min for 50, if answers stay this short.
- Memory: the model used 5.5 GB. System swap in use rose from 0.9 GB before the run to about 4.2 GB after the first episode, with no visible slowdown. Close other applications for the main run.

**Follow-up:** the author chose to add a brief reasoning step (see the main README). This pilot covers the code-only version.

## Points raised for the main study

1. **The answer format leaves no room for reasoning.** The final instruction asks for code only, in both arms, and answers were 17-27 tokens long. Both failed targets were failed in both arms with code that contradicts examples in the prompt (`implies`: `a != b` and `a and b`; `clamp_to_0_9`: `x - 1 if x > 0 else 0` twice). On the harder main targets this could leave few successes in either arm, and so little information about delivery.
2. Three of five targets passed in both arms, two in neither, none in only one. With so few targets this says nothing about the main study.

## Reading note

The report's prompt speed (484 tokens/s) is inflated: Ollama counts cached prompt tokens but times only new ones. Generation speed (14.4 tokens/s) and elapsed times are unaffected.
