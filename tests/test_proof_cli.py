import os
from pathlib import Path
import subprocess
import sys
import unittest

class InteractiveProofTests(unittest.TestCase):
    def test_portable_terminal_accepts_an_attempt_then_quits(self):
        root=Path(__file__).resolve().parents[1]
        env={**os.environ,"PYTHONIOENCODING":"ascii:strict"}
        p=subprocess.run([sys.executable,"proof_repair.py","--case","consecutive"],
                         input='{"kind":"attempt","method":"residues","values":[0,0]}\nquit\n',
                         capture_output=True,text=True,env=env,cwd=root)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('"accepted": true',p.stdout)
        self.assertIn('"assistance_seen": "none"',p.stdout)
