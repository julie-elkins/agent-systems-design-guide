# Customer-proxy build and defense

## Decision

Use one clearly fictional stakeholder brief to connect a learner's build,
evaluation evidence, revision, and final defense. Keep the case public-safe,
synthetic, and separate from any live customer or production system.

## Instead of

Building a customer-facing training platform, presenting a short course as
enterprise production experience, or adding a general-purpose learner agent
before the learning contract is defined.

## Why

A customer proxy gives learners a concrete decision, constraints, failure
cost, and change request to reason about. The defense makes design judgment
visible without requiring private data, production permissions, a live
customer, or a large instructor team.

The pattern should use the existing evidence contract and keep these roles
separate:

- a **coach**, which helps the learner understand the brief or find approved
  material;
- an **evaluator**, which judges an artifact or run against explicit criteria;
- a **reviewer**, who interprets evidence and can hold or revise the
  recommendation; and
- a **stakeholder**, who owns the fictional decision being modeled.

## Pattern

1. State the stakeholder decision and cost of being wrong.
2. Give the learner an incomplete request and require clarification questions.
3. Declare technical, safety, privacy, accessibility, cost, and reliability
   constraints.
4. Require a positive case, an ambiguous case, an unanswerable or stale-source
   case, and a high-impact case.
5. Require a workflow or architecture map before implementation.
6. Introduce one stakeholder change request after the first review.
7. Require the learner to identify changed contracts, rerun evidence, and
   explain what remains unknown.
8. End with a written defense and an optional facilitator discussion.

The defense should answer what was built, what was deliberately excluded,
which evidence supports the recommendation, what partial progress means, what
would cause a hold or escalation, and what smallest next test could change the
decision.

## Verification

Review the artifact against a rubric that checks:

- decision and failure cost;
- task and evidence contracts;
- assumptions and clarification needs;
- positive, ambiguous, unanswerable or stale, and high-impact cases;
- change attribution and rerun evidence;
- accessibility and data boundaries;
- partial progress and remaining uncertainty; and
- final recommendation and next test.

Include a negative control that looks plausible but must be held or escalated.
Keep human approval separate from automated evaluation.

## What this proves

For the declared synthetic case, it can show that a learner connected a
stakeholder request to a bounded workflow, observable evidence, a revision,
and a defensible recommendation.

## What this does not prove

It does not prove production readiness, customer impact, model quality outside
the declared cases, enterprise operating skill, or job performance. A
successful defense is evidence of reasoning in this case, not a universal
competence claim.
