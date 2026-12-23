"""Reply classification. The original JSON-or-SOLVE parser is deliberately not reused.

Final reply:
  submitted, strict=True   reply is SOLVE: + one fenced block and nothing else
                           (reason_first: REASONING: + text without code blocks, then the same)
  submitted, strict=False  code is unambiguous but the format deviates (pre-declared leniency)
  If SOLVE: with code appears more than once, the last one is the final answer.
  empty / truncated / no_code / ambiguous   -> failure to submit; nothing is executed
Continuation reply (sequential turns 1-9):
  ok            NEXT or NEXT:
  early_solve   contains SOLVE: or a function definition; never executed
  empty / truncated / invalid
The schedule never depends on the classification: the next example is always delivered.
"""
import ast
import re

FENCE = re.compile(r"```[ \t]*(?:python|py)?[ \t]*\r?\n(.*?)```", re.DOTALL | re.IGNORECASE)
STRICT = re.compile(r"\A\s*SOLVE:\s*```(?:python|py)?[ \t]*\r?\n(?:(?!```).)*```\s*\Z", re.DOTALL | re.IGNORECASE)
STRICT_REASON = re.compile(r"\A\s*REASONING:\s*\S(?:(?!```|SOLVE\s*:).)*" + STRICT.pattern[2:], re.DOTALL | re.IGNORECASE)
TAG = re.compile(r"SOLVE\s*:", re.IGNORECASE)
DEF = re.compile(r"^\s*def\s+\w+\s*\(", re.MULTILINE)


def classify_continuation(text, truncated):
    stripped = (text or "").strip()
    if not stripped:
        return "empty"
    if re.fullmatch(r"[`'\"*]*NEXT:?[`'\"*.]*", stripped):
        return "ok"
    if re.search(r"SOLVE\s*:", stripped, re.IGNORECASE) or DEF.search(stripped):
        return "early_solve"
    return "truncated" if truncated else "invalid"


def extract_reasoning(text):
    """Text before the first SOLVE: tag or code block, without the REASONING: label. None if there is none."""
    head = re.split(r"SOLVE\s*:|```", text or "", maxsplit=1, flags=re.IGNORECASE)[0]
    return re.sub(r"\A\s*REASONING:\s*", "", head, flags=re.IGNORECASE).strip() or None


def parse_final(text, truncated, style="code_only"):
    """Return dict(status, strict, code), plus reasoning for reason_first."""
    text = text or ""
    out = {"status": None, "strict": False, "code": None}
    if style == "reason_first":
        out["reasoning"] = extract_reasoning(text)
    if not text.strip():
        out["status"] = "empty"
        return out
    if (STRICT_REASON if style == "reason_first" else STRICT).match(text):
        code = FENCE.search(text).group(1)
        if DEF.search(code):
            out.update(status="submitted", strict=not truncated, code=code.strip("\n"))
            return out
    tags = list(TAG.finditer(text))
    tag = tags[-1] if tags else None
    after_tag = []
    for tag_i in reversed(tags):
        after_tag = [b for b in FENCE.findall(text[tag_i.end():]) if DEF.search(b)]
        if after_tag:
            break
    blocks = [b for b in FENCE.findall(text) if DEF.search(b)]
    if after_tag:
        code = after_tag[0]
    elif len(blocks) == 1:
        code = blocks[0]
    elif len(blocks) > 1:
        out["status"] = "ambiguous"
        return out
    else:
        bare = text[tag.end():] if tag else text
        try:
            tree = ast.parse(bare.strip())
            ok = any(isinstance(n, ast.FunctionDef) for n in tree.body)
        except (SyntaxError, ValueError):
            ok = False
        if not ok or truncated:
            out["status"] = "truncated" if truncated else "no_code"
            return out
        code = bare.strip()
    out.update(status="submitted", code=code.strip("\n"))
    return out
