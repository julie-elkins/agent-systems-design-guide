# Design decision: route the intervention before generating training

## Decided

Use a two-stage system: first route the performance need to an intervention;
then generate a reviewable training draft only when training is the selected
route.

## Instead of

Treating every request for a course, workshop, or lesson as proof that training
is the correct solution, or allowing a generator to publish a finished
artifact without human review.

## Why

A performance gap may be caused by a workflow, tool, permission, information,
or process problem. Training can be expensive and can shift responsibility to
learners when the environment is the real constraint. Separating routing from
generation keeps the decision visible and creates a place to abstain.

The generated artifact also needs more than polished prose. It needs an
observable objective, learner evidence, accessibility path, assessment cases,
source provenance, and a statement of what it does not prove.

## Costs if wrong

If the route is too conservative, a useful training opportunity may be delayed.
If the route is too permissive, the system may create unnecessary training and
hide a workflow or product defect. Keep the first implementation deterministic,
synthetic, and easy for a trainer to override.

## Decided by

Julie Elkins and Codex, 2026-12-15.

## Implementation

- Portfolio prototype: `agent/intervention-navigator.html` and
  `agent/training-builder.html` in the public portfolio repository.
- Course contract:
  [`LEARNING_INTERVENTION_BUILDER.md`](https://github.com/julie-elkins/claude-evaluation-lab/blob/main/course/LEARNING_INTERVENTION_BUILDER.md)
- Training artifact:
  [`TRAINING_ARTIFACT_TEMPLATE.md`](https://github.com/julie-elkins/claude-evaluation-lab/blob/main/course/TRAINING_ARTIFACT_TEMPLATE.md)

## Verification

A reviewer should be able to see:

- the selected route and the evidence that supports it;
- an abstention path for insufficient evidence;
- the observable objective and learner evidence;
- a positive and related-but-insufficient case;
- an accessibility or equivalent-participation path;
- source provenance and revision;
- the human publication gate; and
- a limitation statement.

## What this does not prove

This decision does not prove that a generated draft is technically correct,
accessible for every learner, effective in a workplace, or evidence of
learning impact. Those claims require separate review and evaluation.
