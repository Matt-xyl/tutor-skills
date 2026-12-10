"""Display one archived pilot exchange, distinguishing response evidence from learner outcomes."""
import argparse
import json
from pathlib import Path

DATA=Path(__file__).resolve().parents[1]/"docs"/"results"/"2026-10-20.json"

def lookup(case_id):
    pilot=json.loads(DATA.read_text(encoding="utf8"))
    for case in pilot["cases"]:
        if case["id"]==case_id:
            return {"learner":case["learner_request"],"tutor":case["assistant_response"],
                    "criterion":case["criterion"],"review_result":case["review"]["result"],
                    "exact_model":pilot["model"]["exact_identifier"]}
    raise KeyError(case_id)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("case_id",nargs="?",default="math-02")
    try: case=lookup(p.parse_args().case_id)
    except KeyError: p.exit(2,"Unknown archived case. See docs/results/2026-10-20.json.\n")
    for key,value in case.items():
        print(f"{key}: {value if value is not None else 'not recorded'}")
