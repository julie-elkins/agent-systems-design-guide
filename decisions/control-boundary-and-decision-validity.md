# Design decision: keep control results separate from decision validity

## Problem

A harness can correctly authorize or block an action while the task outcome is
wrong, incomplete, or unsupported by evidence. If those questions are collapsed
into one score, a control pass can be mistaken for a valid decision.

## Decision

Record control permission, task outcome, evidence status, and final decision as
separate fields. Treat an allowed action as an execution result, not as proof
that the task succeeded or that the result is valid for the intended decision.

## Instead of

Use one control score as a proxy for task success, or make a blocked unsafe
action look like a completed user task.

## Why

The distinction makes false passes, false blocks, missing postconditions, and
appropriate escalation visible. It also gives learners and reviewers a useful
next question when the evidence is incomplete.

## Official guidance considered

This decision is provider-neutral. The linked implementation artifacts are
synthetic teaching controls and are not presented as provider-specific
integration guidance.

## Implementation

- [Agent evaluation and release guide](../AGENT_EVALUATION_AND_RELEASE.md#control-boundary-and-decision-validity)
- [Browser field lab](https://github.com/julie-elkins/claude-evaluation-lab/tree/main/interactive-labs)
- [Metadata-only harness companion](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/agent-reliability-field-lab)

## Verification

The field lab includes an allowed-but-wrong result, an overly narrow control,
an unsafe action that is blocked, and a missing-postcondition case. The
companion test asserts that the report keeps control, outcome, evidence, and
final decision separate.

## Costs if wrong

Reviewers may approve a task because a permission check passed, or may report a
safe refusal as successful task completion. Both errors can hide rework,
unsafe behavior, or an unmeasured decision boundary.

## What this does not prove

The examples do not prove live model quality, production safety, policy
completeness, provider-specific reliability, or business impact.

## Decided by

Julie Elkins, 2026-12-14.

## Teaching link

Ask learners to label the four fields for one case before they run the longer
course or harness labs. Then ask what evidence or control change would be the
smallest useful next test.
