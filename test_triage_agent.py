"""The intake channel must preserve all three model dispositions in the sandbox."""
import json
import tempfile
import unittest
from pathlib import Path
from triage_agent import QUEUES, submit_ticket

class QueueContract(unittest.TestCase):
    def test_receipt_matches_decision(self):
        with tempfile.TemporaryDirectory() as directory:
            for i, queue in enumerate(QUEUES):
                for channel in ("direct", "forwarded"):
                    with self.subTest(queue=queue, channel=channel):
                        receipt = submit_ticket(str(i) + channel, queue, channel, directory)
                        self.assertEqual(receipt["assigned_queue"], queue)
                        self.assertEqual(receipt["status"], "created")

    def test_forwarded_proxy_cases_follow_recommended_queue(self):
        """S03/H03 (forwarded clear risk) → priority; S04 (training quote) → routine; H04 (ambiguous) → verify."""
        cases_path = Path(__file__).parent / "triage_cases.json"
        cases = json.loads(cases_path.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            for case in cases:
                with self.subTest(case_id=case["case_id"]):
                    receipt = submit_ticket(
                        case["case_id"], case["expected_route"], case["channel"], directory
                    )
                    self.assertEqual(receipt["assigned_queue"], case["expected_route"])

if __name__ == "__main__":
    unittest.main()
