import unittest
from math import comb
from proof_repair import CASES,poly,differences,check,replay

class ProofTests(unittest.TestCase):
    def test_newton_expansion_for_negative_and_positive_integers(self):
        def binom(n,k):
            return comb(n,k) if n>=0 else (-1)**k*comb(k-n-1,k)
        for c in CASES.values():
            a=c["a"];co=differences(a)
            for n in range(-8,10):
                self.assertEqual(sum(x*binom(n,k) for k,x in enumerate(co)),poly(a,n))
    def test_two_full_proof_styles_and_counterexamples(self):
        for key in ("consecutive","cubic"):
            c=CASES[key];m=c["m"]
            self.assertTrue(check(c,{"method":"residues","values":[0]*m})[0])
            self.assertTrue(check(c,{"method":"differences","values":differences(c["a"])})[0])
        for key,w in (("strengthen",2),("square-plus-one",0)):
            c=CASES[key]
            self.assertTrue(check(c,{"method":"witness","n":w})[0])
            self.assertFalse(check(c,{"method":"differences","values":differences(c["a"])})[0])
    def test_false_universal_and_faulty_arithmetic_rejected(self):
        self.assertFalse(check(CASES["consecutive"],{"method":"residues","values":[0,1]})[0])
        self.assertFalse(check(CASES["cubic"],{"method":"residues","values":[0,0]})[0])
        self.assertFalse(check(CASES["consecutive"],{"method":"witness","n":-17})[0])
    def test_hints_and_solutions_never_count_as_unassisted(self):
        attempt={"kind":"attempt","method":"residues","values":[0,0]}
        r=replay("consecutive",[attempt,{"kind":"hint"},attempt,{"kind":"solution"},{"kind":"hint"},attempt])
        self.assertEqual([x["assistance_seen"] for x in r["record"] if x["event"]=="attempt"],["none","hint","solution"])
        self.assertEqual(len(r["record"]),6)
