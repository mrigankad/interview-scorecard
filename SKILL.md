---
name: interview-scorecard
description: |
  Turns a job role into a structured interview loop: competencies grouped so each group gets one interview, three to five questions per interview with a "what good looks like" anchor, a 1 to 4 scale with anchors, a scorecard template, and debrief rules that score before discussing.
  Runs a checker that flags uncovered competencies, missing anchors, undefined scales and off-limits topics such as age, family, religion or origin.
  Use when someone asks for an interview plan, a scorecard, interview questions for a role, a hiring rubric, or a debrief process. Trigger phrases: "interview scorecard", "interview loop for", "hiring rubric", "interview questions for a", "debrief template".
metadata:
  version: "1.0.0"
---

# Interview scorecard

## Why it exists
Most interview loops are a list of favourite questions and a debrief where the loudest opinion wins. Candidates get scored on how the interviewer felt, two interviewers ask about the same thing, and nobody can say later what evidence a decision rested on. The result is slow, unfair, and hard to defend.

The fix is not a longer list of questions. It is a smaller set of decisions made before the first candidate arrives, and a record of the evidence behind each one.

A scorecard fixes that by deciding the competencies first, giving each one a single interview, writing the standard for a good answer before any candidate sits down, and forcing scores to be written before anyone speaks. The checker keeps the document honest: every competency is probed, every question has a standard, and no question asks about things the candidate cannot lawfully be judged on.

## Working rules
- Competencies come from the work, not from a list of virtues. Each one must describe an action someone can observe.
- One interview per competency group. Two interviews for one group means one of them is wasted, and a group with no interview means its competencies go untested.
- Every question has a "good looks like" written before the interview starts.
- The scale is 1 to 4 with no midpoint. Each point has an anchor describing evidence.
- Scores come before discussion. Written evidence comes before the score.
- Ask every candidate the same core questions in the same order. Follow-ups can differ.
- No questions about age, family, religion, origin, health, politics, orientation, or other personal topics. Those are FAIL lines in the checker.
- Use the words of the job. A scorecard for a data role does not carry the words of a sales role.
- Write the scorecard before the candidate list exists. A rubric written around one strong candidate will mark everyone else down for not being that person.
- Keep the sheet to one page per candidate per interview. A longer sheet gets filled in after the meeting, from memory.

## How to work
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

## Output spec
A markdown scorecard with these sections in this order:
- `# Scorecard: <role>`
- `## Scale`: four lines, points 1 to 4 with anchors.
- `## Competencies`: one line each as `- id | group | name`.
- `## Interview: <name> | <group>` for each interview, with a `Covers:` line, then `### Question:` blocks each with `Competency:` and `Good looks like:` lines.
- `## Debrief`: the rules as bullets.

The same content saved as JSON (schema in `references/scorecard-template.md`) for the checker. The loop summary follows the scorecard: interview names, durations, who covers which group, and the calibration date.

## 1. Competencies are actions
Before: "Passion for data."
After: "Finds the cause of a failure in a live system." An interviewer can ask for an example of that and score it.

## 2. One interview per group
Before: four interviews, two of them both testing "communication".
After: one "Communication" interview covering "explains to a non-specialist" and "handles competing requests". The other interviews are not asked to repeat it.

## 3. Every competency is probed
Before: "Ownership" is in the scorecard but no question tests it.
After: the Ownership interview asks "Describe a problem nobody had assigned to you that you chose to fix." The checker fails any competency with no interview.

## 4. Each question has a standard
Before: `{"text": "Tell me about yourself."}`
After: `{"text": "Describe a fix you shipped that did not solve the original problem.", "competency": "ownership", "good_looks_like": "Says how the gap was found, what was reopened, and how the affected people were told."}`

## 5. Three to five questions
Before: one question per interview, which gives one data point per competency.
After: three questions per interview, so one weak answer does not decide the score. Five is the maximum; more than five and the interview runs over.

## 6. A four-point scale with no midpoint
Before: a 1 to 5 scale where most candidates land on 3.
After: 1 to 4. The interviewer must lean one way. A "3" is the bar and needs named evidence on the sheet.

## 7. Anchors describe evidence
Before: `"3": "Good answer."`
After: `"3": "Gives a specific example, names the trade-off and explains the choice they made."` The checker warns on anchors shorter than 15 characters and on repeated anchor text.

## 8. Evidence before score
Before: the sheet has a score column and no evidence column.
After: each competency row has a score and a space for a quote or a specific action. Write the evidence first; the score follows from it.

## 9. Score before discussion
Before: the panel discusses the candidate, then each person gives a score that matches the room.
After: the debrief rule says scores are submitted before the debrief opens. The checker fails a scorecard whose debrief rules do not say this.

## 10. Discussion changes a score only with evidence
Before: "The hiring manager thinks they are a 4, so let's make it a 4."
After: "Show me the example that makes it a 4." A stronger opinion is not evidence.

## 11. Same core questions for every candidate
Before: two candidates for one role get different questions, and the one with the easier questions gets the offer.
After: the same questions in the same order, and follow-up probes from the list. Record any follow-up in the evidence column.

## 12. No personal topics, direct or by proxy
Before: "How old were you when you first wrote code?" (a question about age dressed as experience).
After: "How long have you worked in data platforms, and what did you build in the last three years?" The checker fails text that mentions age, family, religion, origin, health, political views, orientation or criminal record. It warns on salary history and home address.

## 13. Do not write personal details on the sheet
Before: the interviewer notes that a candidate has young children and writes it as a concern.
After: the note is not written. If a candidate volunteers personal information, the interviewer moves on and the sheet does not record it. Debrief rule 5 in the template covers this.

## 14. Competencies of the role, not a culture
Before: "Culture fit" as a competency with a score.
After: the culture the company wants is written as actions: "gives and takes review", "follows a problem to done". "Fit" is a word that hides bias, so the competency library says to avoid it.

## 15. Keep the scorecard to the role
Before: a sales role scored on "debugging" because the template came from an engineering loop.
After: competencies, questions and anchors are written for this role's work. Copying a loop from another role is a starting point, and every line gets rewritten.

## 16. A question tests one competency
Before: "Tell me about a hard decision and how you communicated it to your team." (judgement and communication)
After: two questions, one in each group's interview, each with its own anchor. A question with two competencies cannot be scored cleanly.

## 17. Calibrate before the first candidate
Before: the loop starts, and the first two interviewers give a 4 and a 2 for the same answer.
After: two interviewers score one practice answer on the same sheet. Where they differ by two points, the anchor is rewritten until they agree, and the calibration date goes on the scorecard.

## 18. Two interviewers, one group
Before: both interviews in the "Judgement" group are run by different people, asking different questions, and the scores cannot be compared.
After: one interviewer per group, or a named pair who both use the same questions and anchors. The checker warns when a group has two interviews.

## When not to act
- The role has no defined work yet. Ask for two real examples of the work before drafting anything. Write the three weeks of work first; a scorecard built from a job title alone will be a list of traits.
- The request is to screen a named candidate's CV or social profile against the scorecard. Do not score a person from a profile. The scorecard is for the interview.
- The request is to rank candidates by the scorecard with no interview evidence. Scores need interview evidence written first.
- The hiring decision is already made and the scorecard is for a record. Say so, and do not invent evidence that the interview did not produce.
- The team wants personal questions "to get to know the candidate better". Decline the questions and offer a warm opening instead, such as "What drew you to this role?".
- The role is for a government or regulated post with a fixed exam or selection rule. Use the rule that applies and only the checks the rule allows; this skill's scorecard can sit beside it, not replace it.

## What to return
- The scorecard file (`scorecard.md` or `scorecard.json`) and the path.
- The loop layout: interview names, groups, durations, the interviewer for each group.
- The checker output: score, WARN lines kept with the reason.
- The calibration plan: who scores the practice answer and where the anchors are checked.
- A short note on any competency that is hard to probe in an hour and how it was handled.
- The list of topics an interviewer must not raise, taken from the off-limits table, for the interview pack.
- A one-line reason for each competency choice, so a later reviewer can see why it is on the list.
- Any personal-topic WARN the checker raised, with the reason it stays or the wording that replaced it.
- The scorecard file path and the checker score on the first line of the reply, so the next reviewer starts from the number.

## References
- `references/competency-library.md`: how to pick competencies, naming rules, common groups, role families, competencies to avoid.
- `references/question-bank.md`: question shapes, a method for writing good questions, sample questions per group, follow-up probes, the off-limits table with safe alternatives.
- `references/scorecard-template.md`: the 1 to 4 scale with anchors, the sheet, the JSON form, loop layout, debrief rules, calibration.
- `scripts/check_scorecard.py`: lints the JSON or Markdown scorecard. Run with `python -I`. Examples are in `scripts/examples/`.
