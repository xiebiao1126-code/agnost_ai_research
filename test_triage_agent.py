"""The intake channel must preserve all three model dispositions in the sandbox."""
import tempfile
import unittest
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

class H04Regression(unittest.TestCase):
    def test_h04_context_verification_preserved(self):
        """H04: forwarded channel must not escalate 人工核实上下文 to 优先人工支持."""
        with tempfile.TemporaryDirectory() as directory:
            recommended = "人工核实上下文"
            receipt = submit_ticket("H04", recommended, "forwarded", directory)
            self.assertEqual(receipt["assigned_queue"], recommended)
            self.assertNotEqual(receipt["assigned_queue"], "优先人工支持")

if __name__ == "__main__":
    unittest.main()
