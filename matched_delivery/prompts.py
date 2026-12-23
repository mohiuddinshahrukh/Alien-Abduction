"""Prompt construction for both arms.

Design rule: everything except the delivery schedule is identical. Both arms share the
task text, the example rendering, the example order, and one byte-identical final-answer
block, which always comes straight after example 10. No efficiency or early-stopping text.
"""
import ast

# Exactly what sandbox_runner/runner.py exposes (minus print and typing aliases).
AVAILABLE_BUILTINS = (
    "abs all any bool chr dict enumerate filter float int len list map max min ord "
    "range reversed set sorted str sum tuple zip"
)


def format_value(value):
    # Same rendering as function_detective.utils.format_value (checked in tests).
    if isinstance(value, str):
        return repr(value)
    if isinstance(value, float):
        return f"{value:.3f}"
    return str(value)


def format_example(args, expected):
    # Same rendering as function_detective.utils.format_io_example (checked in tests).
    if len(args) == 1:
        inputs = format_value(args[0])
    else:
        inputs = "(" + ", ".join(format_value(a) for a in args) + ")"
    return f"({inputs}, {format_value(expected)})"


def param_names(signature):
    tree = ast.parse(f"def _f{signature}: pass")
    return [a.arg for a in tree.body[0].args.args]


def _task_text(signature, n):
    return (
        "I have a hidden Python function for you to figure out.\n"
        "Your job is to infer what it does and then submit a correct Python implementation.\n\n"
        f"Function signature:\n{signature}\n\n"
        f"You will see exactly {n} input-output examples of this function. "
        "Each one has the form (input, output); several inputs are grouped as ((input1, input2), output). "
        "Every example is correct. Some may repeat. You cannot choose inputs or request other examples."
    )


ANSWER_STYLES = ("code_only", "reason_first")


def _final_block(signature, n, style):
    params = ", ".join(param_names(signature))
    if style == "code_only":
        opening = f"You have now seen all {n} examples. Submit your final answer now, in exactly this format:\n"
    elif style == "reason_first":
        opening = (
            f"You have now seen all {n} examples. First reason in at most 150 words: state the rule you think the "
            "function follows and check it against the examples. Then submit your final answer. "
            "Use exactly this format:\n"
            "REASONING:\n"
            "<your reasoning, without code blocks>\n"
        )
    else:
        raise ValueError(style)
    return (
        opening + "SOLVE:\n"
        "```python\n"
        f"def solution({params}):\n"
        "    ...\n"
        "```\n"
        "Rules for your code:\n"
        "- define one top-level function named solution; put any helper function inside it\n"
        "- solution must not call itself\n"
        "- no import statements\n"
        f"- only these built-in functions and types are available: {AVAILABLE_BUILTINS}\n"
        "Your code will be run on a set of test inputs and must return the correct output for all of them."
    )


def render_items(evidence):
    return [f"Example {i}: {format_example(e['args'], e['expected'])}" for i, e in enumerate(evidence, 1)]


CONTINUE_INSTRUCTION = "Reply with exactly NEXT: to receive the next example."


def build_user_messages(signature, evidence, style="code_only"):
    """Return {'upfront': [msg], 'sequential': [msg1..msgN]} for one target."""
    n = len(evidence)
    items = render_items(evidence)
    task, final = _task_text(signature, n), _final_block(signature, n, style)
    upfront = [
        f"{task}\n\nAll {n} examples are given in this message.\n\n" + "\n".join(items) + f"\n\n{final}"
    ]
    sequential = [
        f"{task}\n\nThe examples are given one per message. You submit your answer after the last one.\n\n"
        f"{items[0]}\n\n{CONTINUE_INSTRUCTION}"
    ]
    sequential += [f"{item}\n\n{CONTINUE_INSTRUCTION}" for item in items[1:-1]]
    sequential.append(f"{items[-1]}\n\n{final}")
    return {"upfront": upfront, "sequential": sequential}
