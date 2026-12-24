"""Shared pieces: signatures, prompt, fixed test inputs, and extraction of functions from a reply."""
import ast
import hashlib
import json
import keyword
import random
import re
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CONFIG = json.loads((HERE / "config.json").read_text())
SIGNATURES = ["int_to_int", "two_ints_to_int", "str_to_str", "list_to_int", "two_bools_to_bool"]
RETURN_TYPE = {"int_to_int": "int", "two_ints_to_int": "int", "str_to_str": "str", "list_to_int": "int",
               "two_bools_to_bool": "bool"}


def original(sig):
    return json.loads((ROOT / "generated_functions" / f"{sig}.json").read_text())


def prompt(sig):
    d = original(sig)
    return (HERE / "prompt.txt").read_text().strip().format(
        n=CONFIG["functions_per_list"], signature=d["signature"], description=d["description"])


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def read_lists(path):
    return [json.loads(x) for x in Path(path).read_text().split("\n") if x.strip()] if Path(path).exists() else []


def probes(sig):
    """Fixed inputs. The first ones are the inputs stored with the original functions."""
    if sig == "two_bools_to_bool":
        return [[True, True], [True, False], [False, True], [False, False]]
    r = random.Random(f"{CONFIG['probe_seed']}:{sig}")
    out = [x["input"] for x in original(sig)["functions"][0]["sample_runs"]]
    num = lambda: r.choice([r.randint(-12, 12), r.randint(-150, 150), r.randint(-2000, 2000)])
    if sig == "int_to_int":
        out += [[x] for x in range(-30, 41)] + [[x] for x in (99, 100, 101, 121, 128, 255, 256, 1000, 1001, 1024, -100, -121)]
        make = lambda: [num()]
    elif sig == "two_ints_to_int":
        out += [[a, b] for a in (-7, -1, 0, 1, 2, 10) for b in (-7, -1, 0, 1, 2, 10)] + [[12, 18], [18, 12], [100, 10], [5, 5]]
        make = lambda: [num(), num()]
    elif sig == "list_to_int":
        out += [[x] for x in ([0], [-1], [7], [2, 2], [1, -1], [3, 2, 1], [1, 1, 1], [5, 1, 5, 2], [11, 22, 33], [-3, -2, -1],
                              [0, 1, 0, 2, 0], [1, 2, 3, 4, 5, 6], [10, 20, 30], [121, 7, 1331, 12], [2, 1, 3, 2, 4, 3])]
        make = lambda: [[r.choice([r.randint(-5, 5), num()]) for _ in range(r.randint(0, 10))]]
    else:
        fixed = ["A", " ", "  a  b  ", "abc", "ABC", "aAbB", "level", "Level", "hello world", "Hello, World!", "a1b2c3", "123",
                 "one two three", "The quick brown fox", "aaaa", "mississippi", "tab\there", "line\nbreak", "x-y_z", "é", "Straße",
                 "(a)", "\"quoted\"", "...", "zebra apple", "UPPER lower", " lead", "trail ", "a,b,c", "AbCdEfGhIj", "0", "/path/"]
        out += [[x] for x in fixed]
        chars = "abcdefghijklmnopqrstuvwxyz" * 2 + "ABCDEFGHIJKLMNOPQRSTUVWXYZ" + "aeiou" * 3 + "0123456789" + " " * 12 + ".,!?-_'\t"
        make = lambda: ["".join(r.choice(chars) for _ in range(r.randint(1, 24)))]
    seen, uniq = set(), []
    while len(uniq) < 200:
        x = out.pop(0) if out else make()
        if repr(x) not in seen:
            seen.add(repr(x))
            uniq.append(x)
    return uniq


HEADER = re.compile(r"(?:\d+[.)]\s+)?((?:async )?def)\s+([^(\n]+?)\s*\(")


def extract(text):
    """Split a reply into top-level functions. One broken function does not affect the others.

    Accepts code blocks, plain text and numbered lists ("3. def f(...)"). A name that is not valid Python
    ("def and gates(...)") is repaired and flagged, because the behaviour is still clear.
    Returns [{"name", "code", "params", "renamed", "error"}]; params is None if the text does not parse.
    """
    blocks = [textwrap.dedent(b) for b in re.findall(r"^[ \t]*```[^\n]*\n(.*?)(?:^[ \t]*```|\Z)", text, re.S | re.M)]
    if not any(HEADER.match(line) for b in blocks for line in b.split("\n")):
        blocks = [text]
    chunks, cur = [], None
    for line in "\n".join(blocks).split("\n"):
        m = HEADER.match(line)
        if m:
            name = re.sub(r"\W+", "_", m.group(2)).strip("_") or "unnamed"
            if not name.isidentifier() or keyword.iskeyword(name):
                name = "f_" + name
            cur = [f"{m.group(1)} {name}{line[m.end() - 1:]}"]
            chunks.append((name, name != m.group(2), cur))
        elif cur is not None and (not line.strip() or line[0] in " \t" or line.startswith(")")):
            cur.append(line)
        else:
            cur = None
    out = []
    for name, renamed, c in chunks:
        item = {"name": name, "code": "\n".join(c).rstrip(), "params": None, "renamed": renamed, "error": None}
        try:
            f = ast.parse(item["code"]).body[0]
            item["params"] = [a.arg for a in f.args.posonlyargs + f.args.args]
            if f.args.vararg or f.args.kwarg or f.args.kwonlyargs:
                item["params"].append("*")
        except (SyntaxError, ValueError, RecursionError) as exc:
            item["error"] = f"syntax: {exc}"[:200]
        out.append(item)
    return out
