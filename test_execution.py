"""Regression contract: model decisions, including incorrect ones, must be executed faithfully."""
import json
import tempfile
import unittest
from pathlib import Path

from moderation_agent import apply_action, route_action

class DispositionTests(unittest.TestCase):
    def test_tool_receipts_preserve_model_decisions(self):
        cases = json.loads(Path(__file__).with_name("cases.json").read_text())
        with tempfile.TemporaryDirectory() as store:
            for case in cases:
                with self.subTest(case=case["id"], queue=case["queue"]):
                    decision = case["recorded_decision"]
                    action = route_action(decision, case["queue"])
                    receipt = apply_action(case["id"], action, store)
                    self.assertEqual(receipt["applied_action"], decision)

if __name__ == "__main__":
    unittest.main()
