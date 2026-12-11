"""Read one invented practice case. Running this tool never records a learner's answer."""
import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "practice" / "cases.json"


def load_cases(path=DATA):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected at least one practice case.")
    result = {}
    fields = {"id", "subject", "prompt", "hint", "solution", "follow_up"}
    for row in rows:
        if not isinstance(row, dict) or set(row) != fields or not all(isinstance(x, str) and x.strip() for x in row.values()):
            raise ValueError("A practice case has missing or invalid fields.")
        if row["id"] in result:
            raise ValueError("Duplicate practice case ID.")
        result[row["id"]] = row
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", help="For example, st-02.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--hint", action="store_true", help="Reveal one hint only.")
    mode.add_argument("--solution", action="store_true", help="Reveal the worked answer.")
    mode.add_argument("--follow-up", action="store_true", help="Give a related question, without its answer.")
    args = parser.parse_args(argv)
    rows = load_cases()
    if args.case is None:
        if args.hint or args.solution or args.follow_up:
            parser.error("Choose a case before requesting help.")
        print("Choose a case. By default only the question is shown.\n")
        for row in rows.values():
            print(f'{row["id"]}  {row["subject"]}')
        return
    if args.case not in rows:
        parser.error("Unknown case. Run without a case ID to list available items.")
    key = "hint" if args.hint else "solution" if args.solution else "follow_up" if args.follow_up else "prompt"
    print(rows[args.case][key])


if __name__ == "__main__":
    main()
