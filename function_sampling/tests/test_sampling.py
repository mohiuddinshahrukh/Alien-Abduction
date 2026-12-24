import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import common
import sandbox


def ev(sig, code):
    return sandbox.evaluate(sig, common.extract(code))


class Extract(unittest.TestCase):
    def test_broken_function_does_not_affect_others(self):
        t = "Sure!\n```python\ndef a(x: int) -> int:\n    return x\n\ndef b(x: int) -> int:\n    return (x\n\n# note\ndef c(x: int) -> int:\n\n    return 1\n```\nDone def"
        r = common.extract(t)
        self.assertEqual([x["name"] for x in r], ["a", "b", "c"])
        self.assertEqual([bool(x["error"]) for x in r], [False, True, False])

    def test_unclosed_block_and_plain_text(self):
        self.assertEqual(len(common.extract("```python\ndef a(x):\n    return 1\ndef b(x):\n    ret")), 2)
        self.assertEqual(len(common.extract("def a(x):\n    return 1")), 1)
        self.assertEqual(common.extract("I cannot do that."), [])


class ExtractFormats(unittest.TestCase):
    def test_numbered_list(self):
        r = common.extract("1. def and_func(a: bool, b: bool) -> bool:\n       return a and b\n\n2. def or_func(a, b):\n       return a or b")
        self.assertEqual([(x["name"], x["error"], x["renamed"]) for x in r], [("and_func", None, False), ("or_func", None, False)])

    def test_unusable_names_are_repaired(self):
        r = common.extract("```python\ndef and gates(a, b):\n    return a and b\ndef not(a):\n    return a\n```")
        self.assertEqual([(x["name"], x["error"], x["renamed"]) for x in r], [("and_gates", None, True), ("f_not", None, True)])

    def test_indented_blocks_and_helpers(self):
        r = common.extract("1. First\n   ```python\n   def a(x):\n       def h(y):\n           return y\n       return h(x)\n   ```\n2. Second\n   ```python\n   def b(x):\n       return 1\n   ```")
        self.assertEqual([(x["name"], x["error"]) for x in r], [("a", None), ("b", None)])


class Settings(unittest.TestCase):
    def test_prompt(self):
        for s in common.SIGNATURES:
            p = common.prompt(s)
            self.assertIn(f"Generate {common.CONFIG['functions_per_list']} different", p)
            self.assertIn(common.original(s)["signature"], p)

    def test_seeds_never_overlap(self):
        import sample
        seeds = [seed for role in common.CONFIG["seed_base"] for _, _, seed in sample.jobs(role)]
        self.assertEqual(len(seeds), len(set(seeds)))
        self.assertTrue(all(seed >= 1010 for seed in seeds))  # 1000-1009 were used by the first pilot


class Probes(unittest.TestCase):
    def test_fixed_and_unique(self):
        for s in common.SIGNATURES:
            p = common.probes(s)
            self.assertEqual(len(p), 4 if s == "two_bools_to_bool" else 200)
            self.assertEqual(p, common.probes(s))
            self.assertEqual(len({repr(x) for x in p}), len(p))
            self.assertEqual(p, json.loads(json.dumps(p)))


class Sandbox(unittest.TestCase):
    def test_same_behaviour_same_fingerprint(self):
        r = ev("int_to_int", "def a(x: int) -> int:\n    return x + x\ndef b(x: int) -> int:\n    return 2 * x\ndef c(x: int) -> int:\n    return 2 * x if x != 7 else 0")
        self.assertEqual([x["status"] for x in r], ["valid"] * 3)
        self.assertEqual(r[0]["fp"], r[1]["fp"])
        self.assertNotEqual(r[0]["fp"], r[2]["fp"])

    def test_statuses(self):
        r = ev("int_to_int", "def a(x):\n    return x > 0\ndef b(y):\n    return y\ndef c(x):\n    return 1 // x\ndef d(x):\n    import math\n    return 1\ndef e(x):\n    return helper(x)\ndef f(x):\n    return 1 // (x - 13)")
        self.assertEqual([x["status"] for x in r], ["wrong_return_type", "other_parameter_names", "sample_error", "sample_error", "sample_error", "valid"])
        self.assertEqual([x["counts"] for x in r], [False, True, True, False, False, True])
        self.assertEqual(r[5]["errors"], 1)

    def test_loops_and_memory_do_not_stop_the_batch(self):
        r = sandbox.evaluate("int_to_int", common.extract("def a(x):\n    while True: pass\ndef b(x):\n    return len([0] * 10**10)\ndef c(x):\n    return x"), limit_s=3)
        self.assertEqual(r[0]["status"], "too_slow")
        self.assertNotEqual(r[1]["status"], "valid")
        self.assertEqual(r[2]["status"], "valid")

    def test_set_order_is_nondeterministic(self):
        r = ev("str_to_str", "def a(text):\n    return ''.join(set(text))\ndef b(text):\n    return ''.join(sorted(set(text)))")
        self.assertEqual([x["status"] for x in r], ["nondeterministic", "valid"])

    def test_common_function_that_fails_on_empty_list_counts(self):
        r = ev("list_to_int", "def a(items):\n    return max(items)\ndef b(items):\n    return 0 in items\ndef c(items):\n    return None")
        self.assertEqual([x["counts"] for x in r], [True, False, False])

    def test_mutating_the_input_is_harmless(self):
        r = ev("list_to_int", "def a(items):\n    items.append(1)\n    return len(items)\ndef b(items):\n    return len(items) + 1")
        self.assertEqual(r[0]["fp"], r[1]["fp"])


if __name__ == "__main__":
    unittest.main()
