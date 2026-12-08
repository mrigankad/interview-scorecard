<p align="center"><img src="assets/logo.png" width="88" alt="interview-scorecard logo"></p>
<h1 align="center">interview-scorecard</h1>
<p align="center">Turns a role into a structured interview loop with anchored questions and fair scorecards.</p>
<p align="center"><a href="https://github.com/mrigankad/interview-scorecard/releases"><img src="https://img.shields.io/github/v/release/mrigankad/interview-scorecard?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="interview-scorecard"></p>
## What it does
Turns a job role into a structured interview loop: competencies grouped so each group gets one interview, three to five questions per interview with a "what good looks like" anchor, a 1 to 4 scale with anchors, a scorecard template, and debrief rules that score before discussing. Runs a checker that flags uncovered competencies, missing anchors, undefined scales and off-limits topics such as age, family, religion or origin. Use when someone asks for an interview plan, a scorecard, interview questions for a role, a hiring rubric, or a debrief process. Trigger phrases: "interview scorecard", "interview loop for", "hiring rubric", "interview questions for a", "debrief template".

## How it works
1. **Define the role.** Write the job title, the three most common weeks of the work, and the two outcomes that tell a good hire from a poor one after six months.
2. **Pick competencies.** Five to eight. Each one is an action, written as a short phrase that says what good looks like. Use `references/competency-library.md` for the method and examples.
3. **Group them.** Four or five groups. Each competency sits in exactly one group. Check that no group holds more than two competencies.
4. **Set the interviews.** One interview per group, named after the group, covering that group's competencies. Plan 45 to 60 minutes each.
5. **Write the questions.** Three to five per interview. Each names its competency and has a "good looks like" of one or two sentences. Use `references/question-bank.md`.
6. **Write the scale.** Four anchors for points 1 to 4, describing evidence. Keep the anchors specific to the role; a generic "good answer" anchor fails the check.
7. **Write the debrief rules.** At least one rule that says scores come before discussion, and one that says discussion changes a score only with named evidence.
8. **Fill the template.** Use `references/scorecard-template.md` for the sheet and the JSON or Markdown form. Save as `scorecard.json` or `scorecard.md`.
9. **Check and fix.** Run `python -I scripts/check_scorecard.py scorecard.json` (or the `.md` file). Fix every FAIL. For each WARN, change the text or write down why it stays. Repeat until there are no FAILs and the score is at least 90.
10. **Calibrate.** Before the first candidate, two interviewers score one practice answer and compare. Rewrite any anchor where they differ by two points.
11. **Return** the scorecard, the loop layout, the checker output and the calibration plan.

## Install
```sh
git clone https://github.com/mrigankad/interview-scorecard ~/.claude/skills/interview-scorecard
```
Restart Claude Code, then ask for it by name or run `/interview-scorecard`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_scorecard.py scripts/examples/scorecard.bad.json
```

## The rules (18)
| # | Rule |
|---|---|
| 1 | Competencies are actions |
| 2 | One interview per group |
| 3 | Every competency is probed |
| 4 | Each question has a standard |
| 5 | Three to five questions |
| 6 | A four-point scale with no midpoint |
| 7 | Anchors describe evidence |
| 8 | Evidence before score |
| 9 | Score before discussion |
| 10 | Discussion changes a score only with evidence |
| 11 | Same core questions for every candidate |
| 12 | No personal topics, direct or by proxy |
| 13 | Do not write personal details on the sheet |
| 14 | Competencies of the role, not a culture |
| 15 | Keep the scorecard to the role |
| 16 | A question tests one competency |
| 17 | Calibrate before the first candidate |
| 18 | Two interviewers, one group |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/competency-library.md` | competency library |
| `references/question-bank.md` | question bank |
| `references/scorecard-template.md` | scorecard template |
| `scripts/check_scorecard.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
