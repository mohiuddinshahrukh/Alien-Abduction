"""Tests only: runs the same runner.py in a plain subprocess, for hand-written code in this file tree.

Never use this for model output: it is not isolated. The experiment runner has no option to select it.
"""
import json
import subprocess
import sys

from matched_delivery.common import REPO
from matched_delivery.sandbox import COMPAT_SOURCE


class TrustedLocalSandbox:
    def __init__(self, timeout_s=5):
        self.timeout_s, self.executed = timeout_s, []

    def image_id(self):
        return "trusted-local-test"

    def health(self):
        return True

    def execute(self, payload, compat=False):
        self.executed.append(json.loads(payload)["guessed_code"])
        cmd = ["-c", COMPAT_SOURCE] if compat else [str(REPO / "sandbox_runner" / "runner.py")]
        return subprocess.run([sys.executable, "-I", *cmd], input=payload, text=True, capture_output=True,
                              timeout=self.timeout_s).stdout
