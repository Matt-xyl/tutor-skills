# Practice cases

From the repository root:

```sh
python scripts/practice_case.py
python scripts/practice_case.py st-02
```

The first command lists IDs and subjects. The second prints only the question. To ask for one cue, use `python scripts/practice_case.py st-02 --hint`. Use `--solution` for the worked answer or `--follow-up` for a related question. Nothing is recorded or graded. The tool uses Python 3.10 or later and needs no extra packages or accounts.

Four cases cover comparisons and probability, two use short Python traces and two check mathematical proofs. These are original fictional examples. [The data file](cases.json) contains the questions and keys together, so opening it exposes the solutions. The [recorded tutor trials](../results/2026-12-11.md) used other prompts.

The skill-only ZIP on the release page contains the seven tutor folders. To run these Python commands, use the full source checkout or GitHub’s source archive instead.
