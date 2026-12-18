# Shared human/agent handoff

## Problem

People and agents may work on the same editable artifact while the accepted
version remains difficult to identify. A clean-looking shared document can hide
stale revisions, competing edits, unclear ownership, or missing approval.

## Decision

Keep the repository or other declared canonical source as the place where the
accepted version lives. Use the shared document as a review surface. Record the
source revision, section ownership, permitted agent scope, competing-edit
resolution, and human approval before returning the reviewed change to the
canonical source.

## Instead of

Treating the shared document as an implicit source of truth or allowing an agent
to write an accepted change back without an explicit review and reconciliation
step.

## Why

The handoff is a workflow boundary, not a document-format feature. Making the
return to the canonical source explicit preserves revision identity and gives a
person a visible approval point before the change becomes accepted work.

## Official guidance considered

No external guidance was required for this public pattern. The companion
[Agent evaluation and release guide](../AGENT_EVALUATION_AND_RELEASE.md) provides
the related revision, approval, evidence, and rollback boundaries.

## Implementation

- [Shared human/agent handoff pattern](../README.md#7-shared-humanagent-handoff)
- [Agent evaluation and release](../AGENT_EVALUATION_AND_RELEASE.md)

## Verification

Review a handoff record and confirm it names the starting revision, section
owners, permitted agent edits, conflict-resolution path, approval state, and
accepted revision. Missing approval or revision identity keeps the handoff
unresolved.

## Costs if wrong

The workflow may add one reconciliation step. If the pattern is omitted, an
agent or reviewer may act on stale content or mistake comments and formatting
for approval.

## What this does not prove

The pattern does not prove that the shared document is current, that no unseen
edit exists, or that the approved content is correct outside the declared
review.

## Decided by

Julie Elkins, 2026-12-18.

## Teaching link

Use this record to practice a handoff on a synthetic Markdown artifact. Identify
the source revision, assign section owners, make one bounded agent edit, record
the review result, and reconcile the accepted change explicitly.
