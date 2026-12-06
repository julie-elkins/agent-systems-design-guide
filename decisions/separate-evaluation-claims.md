# Design decision: separate artifact quality, evidence completeness, and evaluator validity

## Problem

An evaluation can produce a plausible score while three different things are
unclear:

- whether the generated artifact met its declared quality criteria;
- whether the required checks actually ran and produced sufficient evidence;
  and
- whether the evaluator itself catches important false passes and agrees with
  calibrated human judgments.

If these are collapsed into one number, a polished artifact can hide missing
evidence, and a green score can hide an invalid evaluator.

## Decision

Report three dimensions separately before considering any aggregate summary:

1. **Artifact quality** — whether the output meets the declared rubric and
   evidence requirements.
2. **Evidence completeness** — whether the checks required to support that
   judgment ran and produced observable evidence.
3. **Evaluator validity** — whether the scorer catches seeded false passes and
   has been compared with calibrated human judgments.

Treat evidence completeness and evaluator validity as preconditions for a
decision, not as preferences that can be traded for a higher artifact score.
Use `not_evaluated` when required evidence is missing or invalid.

Keep the roles distinct as well:

- a **generator** proposes an artifact;
- a **harness** runs the declared cases and records observable evidence;
- an **evaluator** judges the artifact against criteria; and
- a **benchmark** compares systems over a declared case set.

## Instead of

Reporting one composite score, treating a successful model call as proof that
the evaluation completed, or assuming a second scoring pass is valid merely
because it uses a different function.

## Why

The generalized evaluation-question engine needs to compare authoring quality
without losing the assurance controls that establish whether the comparison is
trustworthy. Keeping the dimensions separate makes it possible to say exactly
what improved, what was not checked, and whether the measurement itself is
ready to support the decision.

## Official guidance considered

No external source is treated as approval authority for this pattern. The
decision is supported by the public synthetic work in the
[Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness),
and the [Agent Systems Design Guide evaluation layers](../EVALUATION_LAYERS.md).
The generalized question-engine implementation remains in a private
repository; this public decision record contains only the reusable pattern.

## Implementation

- [Agent Assurance Harness evidence contract](https://github.com/julie-elkins/agent-assurance-harness)
- [Question-level evaluator contract](question-level-evaluator-contract.md)
- [Constrained multi-objective evaluation](constrained-multi-objective-evaluation.md)

## Verification

Run a synthetic comparison containing:

1. a low-quality artifact with complete evidence;
2. a promising artifact with missing evidence, which must remain
   `not_evaluated`; and
3. a deliberately weak evaluator that produces a false pass.

The report must preserve the three dimensions separately, catch the false
pass, and refuse to treat missing evidence as success.

## Costs if wrong

The separate reports add review work and may prevent a quick ranking when
evidence or evaluator calibration is incomplete. Collapsing the dimensions has
the higher cost: the project could optimize the artifact while silently
optimizing the measurement error.

## What this does not prove

The three dimensions do not prove broad model capability, production safety,
human learning, or generalization beyond the declared cases, revisions,
environment, and decision policy.

## Decided by

Julie Elkins, confirmed 2026-12-06.

## Teaching link

Use [Three evaluation claims before one score](https://github.com/julie-elkins/ai-teaching-strategies/blob/main/strategies/three-evaluation-claims.md)
with the synthetic cases from the generalized question-engine design.
