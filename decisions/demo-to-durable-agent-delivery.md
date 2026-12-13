# Design decision: move from a promising agent demo to durable delivery

## Problem

It is now inexpensive to build a first agent workflow. The harder question is
whether a team can keep the workflow understandable, secure, portable,
reviewable, and useful after the first change.

The risk is not only that the first version is wrong. A later change can
silently break an earlier behavior, preserve an unsafe permission, lose the
reason a line of code exists, or create more review work than the team can
absorb.

## Decision

Treat the path from demo to durable delivery as an explicit evidence path with
five checkpoints:

1. **Decision and ownership** — name the user decision, decision owner,
   operating owner, and failure cost before expanding the build.
2. **System boundary** — record the model, tools, permissions, data sources,
   provider assumptions, state, and external side effects.
3. **Change evidence** — compare a proposed harness or code change with an
   unchanged control using the same task set, evaluator, budget, and
   permissions.
4. **Operational acceptance** — verify tests, review capacity, monitoring,
   rollback, retention, and handoff before calling the workflow durable.
5. **Reusable learning** — separate customer- or repository-specific facts from
   patterns that can safely become a guide, template, regression case, or
   lesson.

A **harness** is the surrounding instructions, tools, permissions, state, limits,
and evidence capture that run an agent. A harness change is not successful
because it is shorter or more elegant. Keep the change only when the measured
benefit is real and the required controls and task outcomes do not regress.

For agent-assisted code changes, preserve a short accepted specification or
decision record as the authoritative explanation. Conversation history can
provide supporting provenance, meaning a record of where a decision or change
came from, but it should not be the only source of truth. Define retention,
access, redaction, and deletion behavior before storing conversation records.

For high-volume agent delivery, measure throughput together with review
capacity, test signal quality, rollback time, failure rate, and human time. A
large number of merged pull requests is evidence of activity, not by itself
evidence of reliability or business value.

## Instead of

Treating a working demo, a shorter prompt, a preserved conversation, or a high
pull-request count as proof that an agent workflow is durable, safe, portable,
or valuable.

## Why

The expensive failures appear after the first success: unclear ownership,
provider lock-in, regressions caused by small changes, weak permission
boundaries, stale memory, missing rollback, and review queues that cannot keep
up with generated changes.

The five checkpoints keep the next decision visible without requiring a large
platform or a provider-specific benchmark. They also give learners and
customer-facing engineers a concrete way to explain what was built, what was
tested, and what remains unverified.

## Implementation

- [Agent evaluation and release](../AGENT_EVALUATION_AND_RELEASE.md)
- [FDE customer delivery templates](https://github.com/julie-elkins/ai-design-guides/tree/main/templates)
- [Claude Evaluation Lab](https://github.com/julie-elkins/claude-evaluation-lab)
- [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness)

## Verification

Reviewers should be able to find:

- the decision and named owners;
- the declared model, harness, tool, permission, and data revisions;
- an unchanged control or baseline;
- task-level outcome, repeated-run reliability, cost, latency, and review
  evidence;
- negative controls and regression cases;
- rollback or disablement criteria;
- the authoritative decision record and provenance boundary; and
- the reusable lesson separated from local implementation details.

## Costs if wrong

If this boundary is too weak, a team may expand agent authority based on
activity or a local success that does not survive change. If it is too strict,
small experiments may become paperwork-heavy. Keep the first path synthetic,
time-boxed, and proportional to the consequence of the decision.

## What this does not prove

These checkpoints do not prove production safety, provider equivalence,
customer adoption, business value, or general model quality. Those claims
require separate evidence for the declared workflow, environment, and decision.

## Decided by

Julie Elkins and Codex, 2026-12-13.
