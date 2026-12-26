"""Check the documented replay outcomes through the same CLI as the screenshot."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReplayConsoleTests(unittest.TestCase):
    def test_console_classifies_all_four_cases(self):
        raw = subprocess.check_output(
            [sys.executable, "scripts/replay.py"], cwd=ROOT, timeout=30
        )
        decisions = json.loads(raw)
        self.assertEqual(decisions, {
            "first": "eligible",
            "retry": "duplicate",
            "different_tenant": "owner_mismatch",
            "inactive": "inactive_tenant",
        })
        print("In-memory replay:", json.dumps(decisions, sort_keys=True))
