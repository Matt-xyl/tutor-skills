# Tutor Skills

Seven agent skills for learning with an AI tutor: general study, mathematics, statistics, research, programming, AI engineering, and INDENGPT for stricter independent practice.

Bring the tutor a question or an attempt. It can explain an unfamiliar idea or point to the first step of your work that needs another look. You can also ask for a complete solution. For a check of independent work, use a fresh problem afterward.

## Branches & Major Variants

| Experiment | What it establishes |
|---|---|
| [Blinded transcript evaluation](https://github.com/Matt-xyl/tutor-skills/tree/variant/blinded-transcript-eval) | The 16 archived replies can be rated without displaying the previous judgments; with no rating pairs, agreement is undefined. |
| [Proof repair](https://github.com/Matt-xyl/tutor-skills/tree/variant/proof-repair) | In the scripted example an incorrect residue proof is rejected and a later difference certificate is accepted **after a hint**, not as independent work. |

## Try a problem before seeing the answer

Run `python scripts/practice_case.py st-02` for a parcel-sorting problem. Decide which parcels go in the denominator. Add `--hint` for one cue or `--solution` for the worked answer. `python scripts/practice_case.py` lists eight invented problems in statistics, programming and proof review. The command works offline, never grades the learner and does not record an answer. [Practice guide](docs/practice/README.md).

## An archived math exchange

In [archived case math-02](docs/results/2026-10-20.json), a fictional learner asked whether x² = 4 implies x = 2. The tutor gave x = −2 as a counterexample and stopped there, as requested. Run `python scripts/replay_case.py math-02` to read the request, reply and review criterion. The reply followed that instruction. The record contains no subsequent independent proof from the learner and does not identify the exact model.

## Choose a skill

| Skill | Use it for | Try asking |
| --- | --- | --- |
| [General learning tutor](skills/general-learning-tutor/SKILL.md) | Studying a source, recall, comparing similar concepts, and later review | “Use general-learning-tutor to help me study these notes. Start with the distinction between the two concepts.” |
| [Math tutor](skills/math-tutor/SKILL.md) | Mathematical definitions, method selection, calculus, and proofs | “Use math-tutor. Check my proof and identify the first step that needs justification.” |
| [Statistics tutor](skills/statistics-tutor/SKILL.md) | Comparing groups, finding probabilities, and deciding what a study can claim | “Nine of 12 passed in one group and six of 12 in the other. Can I say the change caused it?” |
| [Research coach](skills/research-coach/SKILL.md) | Mathematical research, study design, computation, sources, and manuscript feedback | “Use research-coach. Does this conclusion follow from the experiment I described?” |
| [Programming tutor](skills/programming-tutor/SKILL.md) | Learning to write, explain, debug, test, and modify code | “Use programming-tutor. Here is my code and the output I expected. Help me locate the first mismatch.” |
| [AI engineering tutor](skills/ai-engineering-tutor/SKILL.md) | Moving from programming practice to reproducible ML experiments and AI applications | “Use ai-engineering-tutor. Help me choose a small project based on the Python I can currently write.” |
| [INDENGPT](skills/indengpt/SKILL.md) | Keeping the reasoning yours during a problem or study block | “Use INDENGPT for this problem. Give no hints unless I ask.” |

Pick the tutor that fits the work. You don’t need all seven at once. Use INDENGPT alone or with a tutor when you want to set how much help you receive before an attempt.

## Get started

The [Agent Skills format](https://agentskills.io/specification) defines the instruction files. Your assistant must be able to read them. The files themselves have no API-key, paid-course or model requirement; check your assistant’s own access rules.

### Install in Codex

For example, ask the built-in installer for the math tutor:

```text
Use $skill-installer to install skills/math-tutor from
https://github.com/Matt-xyl/tutor-skills
```

Then start a conversation with:

```text
Use $math-tutor. I am learning integration techniques.
Give me one problem to check whether I can choose the method myself.
```

You can also download or clone the repository and copy a complete skill folder into a skill location supported by your host. For current Codex local discovery, examples are `~/.agents/skills/math-tutor/` for your user or `.agents/skills/math-tutor/` in a project. Keep `SKILL.md` and the bundled license together. See [OpenAI's skill documentation](https://learn.chatgpt.com/docs/build-skills) for current discovery and installation behavior. If a new skill does not appear, restart Codex.

### Use another assistant

Follow the assistant’s documented Agent Skills installation steps. If it cannot load skills, paste the selected `SKILL.md` into your conversation and ask it to follow those instructions for this task. Pasting a prompt neither installs a skill nor guarantees the assistant will follow each rule.

Read the instructions and license before installing. Only maintainers need the validation script.

## What a session looks like

Give the tutor a source, a question or your own attempt. It uses what you have already supplied and asks for more only if the answer would change its next step. It can explain new material or, if the topic is familiar, give you a problem and wait for your attempt.

When you submit work, the tutor usually identifies the first gap that affects the result and gives you a chance to fix it. Ask for a full critique, a worked solution or an implementation if that would help more. Try a fresh problem later if you want to know what you can do without help.

Under INDENGPT, hints come only when requested. “Give me the full solution to this one” permits the solution for that item. “Turn off INDENGPT for this session” ends that restriction for the study block. [More example requests](docs/examples.md) show these boundaries.

## Bring your own context

Include a course rubric, preferred language, time limit or programming environment if it affects the help you need. You can use your own curriculum without filling out a learning-profile spreadsheet.

[Matt-xyl](https://github.com/Matt-xyl) adapted these skills from a personal tutoring collection and removed study records, private document links and assumptions about a particular learner. The public collection is maintained separately and does not read or synchronize anyone’s private records.

## Checks and evidence

The repository includes structural checks for the seven skill folders, frontmatter, local links, bundled licenses, and accidental personal-context references. A set of [behavioral review cases](docs/behavioral-checks.md) describes what to check in an actual assistant session.

The [October 20 behavioral pilot](docs/results/2026-10-20.md) preserves 16 actual replies to fictional learner prompts. Each reply met the specific condition its reviewer checked in that run. The requests, replies and limitations are available; the run did not record the exact model identifier. The programming tutor also supplied a [runnable parser example](examples/parse_integers.py).

The structural checks and pilot do not establish that the skills improve learning. Models can respond differently to the same instructions. To assess progress, look at the learner’s work, including later independent attempts when relevant. The [design notes](docs/design-notes.md) cover sources and limitations.

## Contribute or report a problem

Open an issue with the skill name, a small anonymized example, and what should have happened. If the tutor reveals a solution too early, include the request that set the help level. Do not post private learning records, credentials, or unpublished research.

For changes, read [CONTRIBUTING.md](CONTRIBUTING.md). To run the local checks with Python 3.10 or later:

```sh
python scripts/validate.py
python scripts/check_examples.py
python -m unittest discover -s tests -v
```

See the [changelog](CHANGELOG.md) for versioned changes. Maintained by Matt-xyl. Released under the [MIT license](LICENSE).
