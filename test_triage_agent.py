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

if __name__ == "__main__":
    unittest.main()
