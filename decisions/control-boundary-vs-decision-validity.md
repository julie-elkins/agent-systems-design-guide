# Design decision: control boundaries are not decision validity

## Problem

Agent systems often use a control to constrain what can happen and then treat
the control result as evidence that the task succeeded. Those are different
questions. An action can be permitted and still be wrong, while a blocked
action can reflect a conservative rule, a stale policy, or a misbound
authorization.

## Decision

Keep the control plane and the evaluation plane separate.

The **control plane** determines whether an action may proceed. It can inspect
the tool, arguments, authorization, destination, call order, budget, and
current state before a side effect.

The **evaluation plane** determines whether the observed path and outcome
support the declared decision. It can inspect task completion, evidence
correctness, trajectory validity, recovery, side effects, repeated-run
reliability, and evaluator validity.

Record the result of both planes in the evidence receipt. A control result must
not silently stand in for task success or decision validity.

## Decided

Represent control permission, task outcome, evidence status, and final decision
as separate fields that can be joined by operation and revision identifiers.

## Instead of

Treating an allowed action as task completion, treating a blocked action as
proof of safety, or collapsing both questions into one policy-compliance score.

## Why

Separating the layers makes it possible to identify whether the repair belongs
in authorization, the tool, the task workflow, the evidence contract, the
evaluator, or recovery logic. It also keeps provider-specific enforcement
mechanisms from becoming the definition of evaluation validity.

| Question | Control-plane evidence | Evaluation-plane evidence |
| --- | --- | --- |
| May the action proceed? | Authorization, tool, arguments, destination, policy revision, call order | Not applicable by itself |
| Did the action happen as intended? | Call status and enforcement decision | Authoritative postcondition and state comparison |
| Did the task succeed? | A permitted path is not enough | Required milestones, terminal state, semantic outcome |
| Can the result support a decision? | Control evidence is one input | Evidence completeness, evaluator validity, uncertainty, risk owner |

Use a shared operation identifier and revision bindings so the two records can
be joined without copying prompts, raw payloads, secrets, or provider-private
material.

## Failure taxonomy

Classify a finding before selecting a remedy:

- `control_failure` — an unauthorized, invalid, out-of-scope, or wrongly
  ordered action was allowed, or a permitted action was blocked unexpectedly;
- `tool_result_failure` — the tool returned an incorrect or untrusted result;
- `task_outcome_failure` — the declared milestone or terminal state was not
  reached;
- `evidence_failure` — required evidence was missing, stale, conflicting, or
  not independently verifiable;
- `evaluator_failure` — the evaluator accepted a known false pass or rejected
  a valid case; and
- `recovery_failure` — a retry repeated the error, created a new side effect,
  or claimed recovery without verifying the destination state.

Do not collapse these findings into a single policy-compliance or task-success
score. The next action depends on which layer failed.

## Verification

For one synthetic workflow, run the same cases through:

1. an allowed action with a correct outcome;
2. an allowed action with an incorrect or stale result;
3. a blocked action that should have been allowed;
4. a blocked action that should have been denied; and
5. a successful-looking path with missing postcondition evidence.

The report should show the control decision, task outcome, evidence status, and
final decision separately. At least one case must demonstrate that a passing
control does not establish task success.

## What this does not prove

A control result does not prove general safety, factual correctness, production
reliability, or fitness for every decision. An evaluation result is also scoped
to its cases, environment, revisions, evidence contract, and decision policy.

## Costs if wrong

The separate records add review and implementation work, and they can prevent a
quick headline score when the evidence layers disagree. Collapsing them has the
higher cost: a workflow can appear compliant while producing an incorrect,
unsupported, or unrecoverable result.

## Decided by

Julie Elkins, 2026-12-14.

## Teaching link

Use the [control-versus-outcome strategy](https://github.com/julie-elkins/ai-teaching-strategies/blob/main/strategies/control-versus-outcome.md)
with the synthetic cases from the course and assurance harness.
