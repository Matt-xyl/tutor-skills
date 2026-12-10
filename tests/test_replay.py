import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from replay_case import lookup

class ReplayTests(unittest.TestCase):
    def test_pilot_not_an_independence_rating(self):
        row=lookup("math-02")
        self.assertIn("-2",row["tutor"])
        self.assertIsNone(row["exact_model"])
        self.assertNotIn("student_score",row)
    def test_invented_ids_rejected(self):
        with self.assertRaises(KeyError):lookup("not-an-id")
