# Scorecard template

## Scale
A four-point scale with no midpoint. The interviewer must lean one way. Anchors are written for each point, and the anchor is the description of the evidence, not of the person.

| Score | Meaning | Anchor (example for the "debugging" competency) |
|---|---|---|
| 4 | Strong evidence. The bar is cleared with room to spare. | Gives a specific failure with numbers, names the signals checked in order, and says what they would change in the process. |
| 3 | Clear evidence. The bar is met. | Gives a specific failure, names the signals checked, and explains the fix. |
| 2 | Some evidence. Below the bar, with a gap that could close in the role. | Gives one example but cannot say how the cause was separated from the others. |
| 1 | No usable evidence, or evidence of the opposite. | Talks in general terms, or gives an example that does not show the competency. |

Rules for the scale:
- 3 is the bar. A "3" needs a named piece of evidence on the sheet.
- 4 is rare. Write the evidence that earns it, or give a 3.
- Do not average across interviews. Each competency gets its own score from its own interview.
- No "no score" option. If the candidate was not asked, the interviewer says so and the competency is re-interviewed, not guessed.

## Scorecard sheet (one per candidate per interview)
```
Candidate:        <reference, not name>
Role:             <title from the scorecard>
Interview:        <name> (group: <group>)
Interviewer:      <reference>
Date:             <yyyy-mm-dd>

Competency        Score (1-4)   Evidence (what the candidate said or did)
----------        -----------   -----------------------------------------
<competency 1>    _             <quote or specific action, written before scoring>
<competency 2>    _             <...>

Recommendation:   (interviewer's own, written after scores)
```

Write the evidence before the score. A score without evidence is a feeling.

## JSON form
The checker reads this form. The Markdown form in `SKILL.md` carries the same fields.

```json
{
  "role": "<job title>",
  "scale": {"1": "<anchor>", "2": "<anchor>", "3": "<anchor>", "4": "<anchor>"},
  "competencies": [{"id": "debugging", "group": "Technical craft", "name": "<what good looks like>"}],
  "interviews": [
    {
      "name": "Technical craft",
      "group": "Technical craft",
      "covers": ["debugging"],
      "questions": [
        {"text": "<question>", "competency": "debugging", "good_looks_like": "<one or two sentences>"}
      ]
    }
  ],
  "debrief": ["<rule>"]
}
```

## Loop layout
- One interview per competency group, 45 to 60 minutes each, with 3 to 5 questions.
- Each interviewer covers one group. Two interviewers covering the same group is a WARN in the checker and a waste of a candidate's time.
- A final conversation with the hiring manager is allowed, but it scores against the same competencies, not a new list.
- The same questions in the same order for every candidate in a role. Follow-ups may differ.

## Debrief rules
1. Score before discussing. Every interviewer submits scores and evidence before the debrief opens.
2. Start with the spread: the competencies where scores differ most, and the evidence behind each.
3. Discussion changes a score only when a new piece of evidence is named. A stronger opinion is not evidence.
4. Record the final decision and the one reason for it, in the candidate's file.
5. Do not discuss a candidate's personal circumstances. If a personal topic came up in the interview, it is not evidence and is not recorded.
6. The hiring manager decides after the debrief. The panel's scores are on record either way.

## Calibration
Once per role, before the first candidate, two interviewers score the same practice answer on the same sheet. Compare scores. Where they differ by two or more points, rewrite the anchor until they agree. Record the calibration date on the scorecard.
