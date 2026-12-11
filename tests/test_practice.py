"""Check the practice reader and its original numerical and tracing fixtures."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import ast
import json
import os
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from practice_case import load_cases
from package_skills import entries, FOLDERS


class PracticeTests(unittest.TestCase):
    def setUp(self):
        self.rows = load_cases()

    def cli(self, *args):
        return subprocess.run([sys.executable,"-B",str(ROOT/"scripts"/"practice_case.py"),*args],
                              env={**os.environ,"PYTHONIOENCODING":"utf-8"},
                              cwd=ROOT/"skills", capture_output=True,encoding="utf-8")

    def test_packaged_skill_folders_are_self_contained(self):
        files=entries()
        self.assertEqual(len(FOLDERS),7)
        self.assertEqual(set(files),{'INSTALL.txt','skills/statistics-tutor/references/practice.md'} | {f'skills/{folder}/{leaf}' for folder in FOLDERS for leaf in ('SKILL.md','LICENSE')})
        for folder in FOLDERS:
            self.assertEqual(files[f'skills/{folder}/LICENSE'].decode('utf-8'), (ROOT/'LICENSE').read_text(encoding='utf-8'))

    def test_index_hides_answers(self):
        result = self.cli()
        self.assertEqual(result.returncode,0)
        self.assertEqual(len(self.rows),8)
        for case in self.rows.values():
            self.assertIn(case["id"],result.stdout)
            for key in ("solution","hint","prompt","follow_up"):
                self.assertNotIn(case[key],result.stdout)

    def test_no_help_leaks_and_modes_are_explicit(self):
        for id,row in self.rows.items():
            for flags,key in (([],"prompt"),(["--hint"],"hint"),(["--solution"],"solution"),
                              (["--follow-up"],"follow_up")):
                p = self.cli(id,*flags)
                self.assertEqual(p.returncode,0,p.stderr)
                self.assertEqual(p.stdout.strip(),row[key].strip())

    def test_bad_requests_do_not_spill_solutions(self):
        for flags in (["missing"],["--hint"],["st-01","--solution","--hint"]):
            p=self.cli(*flags)
            self.assertEqual(p.returncode,2)
            self.assertFalse(p.stdout)

    def test_distinct_probability_denominators(self):
        a,b=Fraction(9,12),Fraction(6,12)
        self.assertEqual((a-b,(a-b)/b),(Fraction(1,4),Fraction(1,2)))
        self.assertIn("25 percentage points",self.rows["st-01"]["solution"])
        rear,other=Fraction(18,18+9),Fraction(18,18+12)
        self.assertEqual((rear,other),(Fraction(2,3),Fraction(3,5)))
        self.assertIn("18/27 = 2/3",self.rows["st-02"]["solution"])
        self.assertIn("18/30 = 3/5",self.rows["st-02"]["solution"])

    def test_different_pairings_same_mean(self):
        possibilities=[]
        for after in permutations((2,12)):
            diffs=[a-b for a,b in zip(after,(0,10))]
            self.assertEqual(sum(diffs)/2,2)
            possibilities.append(tuple(diffs))
        self.assertEqual(possibilities,[(2,2),(12,-8)])
        self.assertIn("12 and −8",self.rows["st-03"]["solution"])

    def test_trace_and_shallow_copy_oracles(self):
        # Independent, ordinary Python operations; never execute input or JSON.
        n=3
        trace=[]
        for step in (2,-1,0):
            trace.append(n); n+=step
        self.assertEqual((trace,n),([3,5,4],4))
        self.assertIn("3, 5, and 4",self.rows["py-01"]["solution"])
        original=[[1],[2]]
        backup=original.copy()
        backup[0].append(9);backup[1]=[8]
        self.assertIs(original[0],backup[0])
        self.assertEqual((original,backup),([[1,9],[2]],[[1,9],[8]]))
        self.assertIn(str(original),self.rows["py-02"]["solution"])
        self.assertIn(str(backup),self.rows["py-02"]["solution"])

    def test_proof_example_refutes_step_not_claim(self):
        n=4
        self.assertEqual(n*n % 16,0)
        self.assertNotEqual(n%16,0)
        self.assertEqual(n%2,0)
        self.assertEqual(self.rows["ma-02"]["solution"],"Yes.")

    def test_recorded_function_fixture_syntax_and_examples(self):
        # Parse (do not execute) the code printed in the frozen transcript.
        text=(ROOT/"docs"/"results"/"2026-12-11.md").read_text(encoding="utf-8")
        snippet=text.split("```python\n",1)[1].split("\n```",1)[0]
        tree=ast.parse(snippet)
        self.assertEqual(tree.body[0].name,"count_falls")
        self.assertIn("xs[i] < xs[i - 1]",snippet)
        self.assertEqual(sum(b<a for a,b in zip([5,3,3,4],[3,3,4,1])),2)


if __name__ == "__main__":
    unittest.main()
