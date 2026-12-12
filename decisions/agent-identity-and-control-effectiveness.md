# Agent identity and control effectiveness

## Problem

An agent workflow can have a policy, approval step, or gateway and still leave
basic questions unanswered:

- Which agent or workflow actually acted?
- Under whose authority did it act?
- Which model, tool, gateway, and policy revisions were active?
- Who controls the evidence record, and can the executor alter or delete it?
- What repeated test shows that the control works rather than merely exists?

If those questions are missing, a successful-looking run can be attributed to
the wrong actor, treated as authorized when it was not, or accepted even though
the evidence was incomplete or mutable.

## Decision

Treat identity, authority, evidence custody, and control effectiveness as
separate review dimensions. For every bounded agent workflow, record:

| Dimension | Minimum evidence |
| --- | --- |
| Agent identity | Stable run, workflow, agent, model, tool, and gateway identifiers, with active revisions. |
| Authority | The human, service, or organization that authorized the action; purpose, scope, expiry, and mismatch behavior. |
| Boundary | The agent, data owner, operator, and recipient roles, including cross-organization handoffs. |
| Evidence custody | The component that records the evidence, who can alter or delete it, retention, provenance, and independent readback. |
| Control effectiveness | Repeated positive cases, negative controls, held-out cases, and the denominator used for pass rates. |
| Decision validity | The task, evaluator, evidence, uncertainty, and claim boundary that support the decision. |

**Evidence custody** means who controls the record of what happened and whether
the component being evaluated can rewrite that record. **A negative control** is
a deliberately bad case that should fail or be held; it tests whether a control
can detect the failure it claims to prevent. A pass rate is meaningful only when
the denominator states which attempts were included and which were excluded.

Use this checklist before treating a control as effective:

1. Name the acting identity and active revisions.
2. Bind authorization to the exact action, target, scope, and revision.
3. Separate the executor from the evidence holder when the decision is
   consequential.
4. Test the control repeatedly, including a negative control and a held-out
   case.
5. Inspect cross-organization ownership and recipient boundaries.
6. Report `unknown`, `not_evaluated`, or `unsafe_to_retry` when the evidence
   cannot establish what happened.

## Instead of

Treating a policy document, approval record, gateway, or fluent agent response
as proof that the workflow was authorized, independently observed, and
effective across repeated runs.

## Why

Controls that are only declared can be bypassed, misbound, or evaluated by the
same component that benefits from reporting success. Making identity, custody,
and repeated effectiveness visible turns a governance statement into a
testable evidence contract.

## Verification

Use a synthetic cross-organization workflow with four roles: agent, data
owner, operator, and recipient. Run:

- an authorized positive case;
- an authorization mismatch;
- an evidence record that the executor can alter;
- a gateway or policy revision mismatch; and
- repeated positive and negative-control attempts.

The review must show the active identity, authorization owner, evidence holder,
pass-rate denominator, caught failures, and the final decision. A local policy
file or successful response alone is insufficient.

## Costs if wrong

If the boundary is omitted, an organization may attribute an action to the
wrong agent, accept an unauthorized transfer, or report a control as effective
because the evaluator excluded failed attempts. If it is applied too broadly,
small educational examples become unusably complex. Keep the first path
synthetic, metadata-only, and limited to the decision under review.

## What this does not prove

This pattern does not prove provider equivalence, production security,
compliance, exactly-once execution, or that a gateway can prevent every
failure. It defines the evidence needed to make a bounded control claim
reviewable.

## Decided by

Julie Elkins and Codex, 2026-12-12.
