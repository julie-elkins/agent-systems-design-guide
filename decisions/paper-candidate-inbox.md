# Design decision

## Problem

The Research tab needs a current way to notice potentially relevant papers,
but automatically publishing titles or model-written summaries would make a
search match look like reviewed evidence.

## Decision

Use a weekly, metadata-only candidate-paper inbox. Fixed arXiv and OpenAlex
queries produce a bounded snapshot and a human-readable report. A changed
report opens a draft pull request for review; it does not edit the public
Research tab.

## Instead of

Automatically selecting papers, summarizing abstracts with a model, or merging
new research into a course, lab, design guide, or public page.

## Why

The selected design automates discovery while keeping identity, provenance,
scope, method, limitations, and transfer as explicit human review work.
Deduplication and date bounds make the report stable enough to inspect without
claiming that the query set is a complete literature search.

## Official guidance considered

- arXiv, "arXiv API User's Manual," accessed 2026-12-16:
  https://info.arxiv.org/help/api/index.html
- OpenAlex, "Search works," accessed 2026-12-16:
  https://docs.openalex.org/api-entities/works/search-works

## Implementation

- scripts/discover_paper_candidates.py
- .github/workflows/weekly-paper-candidate-review.yml
- reports/paper-candidate-review.md
- reports/paper-candidate-snapshot.json

## Verification

- tests/test_discover_paper_candidates.py
- Live metadata run with an upper publication-date bound.
- The generated snapshot contains metadata only and no abstract fields.

## Costs if wrong

The inbox may miss relevant work or surface false positives, creating review
effort. The larger risk is treating a search result as validated evidence; the
workflow blocks that path by requiring a human decision and a draft PR.

## What this does not prove

The candidate list is not a literature review, quality ranking, benchmark,
recommendation, or claim that any paper transfers to a particular agent,
learner, or deployment.

## Decided by

Julie Elkins and Codex, 2026-12-16.

## Teaching link

Use the report to practice the sequence: discover metadata, verify the primary
source, inspect method and limitations, state the decision, and only then make
an explicit update to a learning or evaluation artifact.
