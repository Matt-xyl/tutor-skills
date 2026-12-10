import unittest
from proof_repair import replay

class FeedbackProvenance(unittest.TestCase):
    def test_wrong_then_correct_then_repeat_are_not_independent(self):
        wrong={"kind":"attempt","method":"residues","values":[0,1]}
        right={"kind":"attempt","method":"residues","values":[0,0]}
        rows=replay("consecutive",[wrong,right,right])["record"]
        self.assertEqual([r["assistance_seen"] for r in rows],["none","feedback","feedback"])
        self.assertEqual([r["prior_attempt_feedback"] for r in rows],[
            {"corrective":0,"confirming":0},{"corrective":1,"confirming":0},{"corrective":1,"confirming":1}])
    def test_confirmation_alone_counts_and_formal_hint_solution_take_precedence(self):
        right={"kind":"attempt","method":"residues","values":[0,0]}
        events=[right,right,{"kind":"hint"},right,{"kind":"solution"},{"kind":"hint"},right]
        rows=[r for r in replay("consecutive",events)["record"] if r["event"]=="attempt"]
        self.assertEqual([r["assistance_seen"] for r in rows],["none","feedback","hint","solution"])
        self.assertEqual(rows[-1]["prior_attempt_feedback"],{"corrective":0,"confirming":3})
