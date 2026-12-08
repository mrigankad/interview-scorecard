# Scorecard: Data platform engineer

## Scale
- 1: Describes the topic in general terms, with no concrete example or number.
- 2: Gives one example but cannot explain the trade-off or what they would change.
- 3: Gives a specific example, names the trade-off and explains the choice they made.
- 4: Gives a specific example with numbers, names the trade-off, and says what they would do differently.

## Competencies
- pipeline-design | Technical craft | Designs data pipelines that survive change
- debugging | Technical craft | Finds the cause of a failure in a live system
- tradeoffs | Judgement | Chooses between options with stated reasons
- ownership | Ownership | Follows a problem through to a fixed state
- explaining | Communication | Explains a technical choice to a non-specialist
- stakeholders | Communication | Handles competing requests from several teams

## Interview: Technical craft | Technical craft
Covers: pipeline-design, debugging
### Question: Walk me through a pipeline you designed that had to change after it shipped.
Competency: pipeline-design
Good looks like: Names the change, the schema or volume shift, and a specific design choice such as versioned schemas or idempotent loads.
### Question: Tell me about a production failure you tracked down. How did you narrow it to a cause?
Competency: debugging
Good looks like: Lists the signals checked in order, how each one ruled a cause in or out, and the final fix with its evidence.
### Question: If a nightly load starts running two hours late with no code change, what do you check first?
Competency: debugging
Good looks like: Checks upstream volume and job queueing before code, and names a way to tell the cases apart.

## Interview: Judgement | Judgement
Covers: tradeoffs
### Question: Describe a decision where you picked the less elegant option. What made it the right call?
Competency: tradeoffs
Good looks like: States both options, the constraint that decided it, and what the candidate accepted as the cost.
### Question: When two designs both meet the requirement, how do you choose between them?
Competency: tradeoffs
Good looks like: Names the criteria in order of weight, such as operating cost, team skill and reversibility, and says when it would stop.
### Question: Tell me about a time you were wrong about a trade-off. What changed your view?
Competency: tradeoffs
Good looks like: Describes the evidence that changed the view and how the candidate updated the decision rule, not only the code.

## Interview: Ownership | Ownership
Covers: ownership
### Question: Describe a problem nobody had assigned to you that you chose to fix.
Competency: ownership
Good looks like: Shows the problem was costing someone something, that the candidate checked it was not already handled, and that they closed it.
### Question: Tell me about a fix you shipped that did not solve the original problem. What did you do next?
Competency: ownership
Good looks like: Says how the gap was found, what was reopened, and how the candidate told the affected people.
### Question: What is a piece of work you handed over, and how did you check the next owner could run it?
Competency: ownership
Good looks like: Names the handover artefacts, such as a runbook or a test, and a specific check that the new owner did it alone.

## Interview: Communication | Communication
Covers: explaining, stakeholders
### Question: Explain a technical choice you made to someone who does not work in engineering.
Competency: explaining
Good looks like: Uses a concrete comparison, leaves out the mechanism, and states the business effect in one sentence.
### Question: Two teams ask for different things from the same dataset. What do you do?
Competency: stakeholders
Good looks like: Asks what each team needs the data for, looks for a shared shape, and names who decides if they still disagree.
### Question: Describe a time you said no to a request. How did the person react, and what happened next?
Competency: stakeholders
Good looks like: Gives the reason in terms of the other person's goal, offers an alternative, and reports the outcome honestly.

## Debrief
- Each interviewer writes and submits scores for their competencies before the debrief starts.
- The debrief opens with the lowest and highest scores, and the evidence behind each.
- Discussion can change a score only when new evidence is named; a stronger opinion is not evidence.
