# Learning intervention and training systems

Training generation should begin with performance consulting, not with a
course format.

The first question is:

> What must change, what evidence shows the gap, and what is the smallest
> intervention that could change it?

The answer may be training, a job aid, a workflow or tool change, coaching, or
more evidence. A course request is not evidence that a course is the right
solution.

## Two connected capabilities

### Learning Intervention Navigator

The navigator accepts bounded planning signals:

- desired performance or behavior;
- context;
- evidence status; and
- accessibility or delivery constraints.

It returns a route, a short decision record, review questions, and a human
handoff. It must be able to abstain when the evidence is missing, the cause is
unclear, or the request is only an opinion.

### Training Builder

The builder accepts an approved training route and produces a draft artifact
with:

- an observable objective;
- audience and prerequisites;
- source provenance and revision;
- orient, demonstrate, practice, and verify steps;
- positive and related-but-insufficient cases;
- learner evidence;
- an accessibility and equivalent-participation path;
- a completion boundary; and
- a statement of what the artifact does not prove.

The builder drafts. A person reviews technical accuracy, source currency,
learner fit, accessibility, assessment quality, and publication readiness.

## Control boundary

The builder must not silently turn a workflow problem into a learner problem.
It must not infer learner ability, make employment or access decisions, or
publish or enroll people. A generated outline is an artifact for review, not
evidence that learning occurred.

## Evidence path

```text
performance signal
        |
        v
intervention route -----> job aid / workflow change / coaching / more evidence
        |
        v
approved training need
        |
        v
draft lesson, lab, workshop, or guided practice
        |
        v
human review ---> pilot or publication decision
```

## Evaluation

Use synthetic cases to check:

- route correctness;
- appropriate abstention;
- evidence and limitation visibility;
- accessibility visibility;
- source and revision capture;
- preservation of human approval; and
- refusal of private or out-of-scope inputs.

Do not use route correctness or draft completeness as a proxy for learning
impact. Learning impact needs separate evidence tied to a declared outcome and
comparison.

## Implementation boundary

The public portfolio prototype is provider-free and deterministic. A future
model-backed implementation would require a separate data, authorization,
budget, retention, evaluator, and release decision. It must preserve the same
route and artifact contracts rather than replacing them with an open-ended
course-writing prompt.
