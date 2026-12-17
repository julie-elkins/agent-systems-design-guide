# Design decision: grounding is not simulation

## Problem

A system can retrieve a relevant interview, ticket, or transcript and still
fail to establish that its response to a new scenario is a valid proxy for a
person or population. Quote matching, speaker attribution, semantic support,
and simulation validity are related checks, but they answer different
questions.

## Decision

Evaluate record-grounding and simulation validity as separate claims. Keep
source attribution, semantic entailment, resistance to leading prompts,
minority-view coverage, abstention, and probe difficulty visible in the report.
Use fixed rules for deterministic checks, independent human review for
ambiguous cases, and public or synthetic fixtures when demonstrating the
method. Do not use a small synthetic-user result as a proxy for human,
customer, or production evidence.

## Instead of

Treating a retrieved quote, a correct factual lookup, or a high aggregate score
as proof that a digital twin can predict how a real person or group would
respond to an unbuilt situation.

## Why

The distinction prevents a fluent or well-grounded answer from silently
becoming a claim about human behavior. It also makes it possible to compare
context selection, prompt pressure, missing evidence, and evaluator severity
without hiding the source of a failure.

## Official guidance considered

This is a provider-neutral public design pattern. The reviewed public
discussion and its [twin-litmus repository](https://github.com/kgkazakos/twin-litmus)
are candidate evidence, not approval authority or a production benchmark.

## Implementation

- [AI Evidence Discovery & Validation](../AI_EVIDENCE_DISCOVERY_VALIDATION.md#61-grounded-simulation-and-synthetic-user-claims)
- [Evaluation Research Checklist](../EVALUATION_RESEARCH_CHECKLIST.md#grounded-simulation-and-synthetic-user-evidence)
- [Trace granularity teaching lab](https://github.com/julie-elkins/claude-evaluation-lab/tree/main/interactive-labs)

## Verification

Use a public or synthetic comparison with matched passages and full-context
conditions, factual and leading prompts, missing-evidence cases, and at least
one minority or dissenting view. The report must keep attribution, entailment,
abstention, robustness, and simulation claims separate and route ambiguous
cases to human review.

## Costs if wrong

Reviewers may mistake retrieval fidelity for predictive validity, overstate a
synthetic result as human evidence, or rank systems based on probe difficulty.
The separate checks add review work, but collapsing them makes the resulting
claim much harder to defend.

## What this does not prove

The pattern does not prove that any digital twin is representative, that a
model understands a participant, that a synthetic response predicts a customer,
or that a public fixture is safe for private records.

## Decided by

Julie Elkins, 2026-12-17.

## Teaching link

Ask learners to label whether each observation concerns retrieval, attribution,
entailment, simulation, robustness, or abstention before interpreting a score.
Then ask which smallest held-out test would change the provisional conclusion.
