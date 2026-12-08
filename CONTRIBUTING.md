# Contributing

## Adding a check
1. Add the check to `lint()` in `scripts/check_scorecard.py`. Each check adds OK, WARN or FAIL rows.
2. If the check reads a new field, add it to the JSON schema in the script docstring and to `references/scorecard-template.md`.
3. Make the good samples pass and the bad sample fail on the new check.

## Adding an off-limits topic
Add a regex to `DENY` (FAIL) or `PERSONAL` (WARN) in the script. Keep the pattern anchored with `\b` so it does not match inside other words. Add the topic and a safe alternative to the table in `references/question-bank.md`.

## Testing the checker
```sh
python -I scripts/check_scorecard.py scripts/examples/scorecard.sample.json
python -I scripts/check_scorecard.py scripts/examples/scorecard.sample.md
python -I scripts/check_scorecard.py scripts/examples/scorecard.bad.json
```
Both samples must score 100 with no FAIL. The bad sample must report a missing role, a scale without point 4, a competency with no name, short question sets, a question without an anchor, an uncovered competency, a group with no interview, a debrief that does not score first, and off-limits topics.

## Style
Plain words. No em or en dashes. Examples are written for a generic data platform role, not for a client or a named person.
