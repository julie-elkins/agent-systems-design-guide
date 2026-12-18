# Agent Systems Design Guide

Reusable design patterns for building AI agents, evaluations, technical-content
systems, MCP servers, and developer tools that can be inspected before they reach
production.

For the complete family of public design guides and the operational material connected
to them, start at the [AI Design Guides hub](https://github.com/julie-elkins/ai-design-guides).
This repository remains the general pattern guide; the hub is the directory, not a copy
of this content.

This guide sits above the implementation repositories:

- [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness)
  demonstrates the patterns in executable, synthetic controls.
- [MCP Server Design Guide](https://github.com/julie-elkins/mcp-server-design-guide)
  applies the same discipline specifically to MCP tool contracts.

The central failure this guide designs against is not an obvious crash. It is a
partial, stale, guessed, refused, or unauthorized result being presented as
complete and safe.

## The design question before the code

Before adding an agent, tool, server, workflow, or evaluation, state:

- who calls it;
- what decision it enables;
- what evidence is required before that decision;
- what it must refuse;
- what remains private;
- how another person can run it;
- how a known failure proves the control still works; and
- how the change can be rolled back.

If those answers are not written down, the build is not yet scoped. More code will
not repair an unclear contract.

For learners preparing to design or discuss evaluations, use the
[evaluation interview crosswalk](EVALUATION_INTERVIEW_CROSSWALK.md). It maps common
questions to decisions, evidence, and limitations without replacing the design
review itself.

For research projects, start with the
[Research Writing Guide](RESEARCH_WRITING_GUIDE.md). It puts the research
question before the artifact and shows how to connect the question, method,
contributions, results, and claim boundary.

For a compact experiment or evidence record, use the
[Research Note Template](docs/templates/research-note-template.md). It covers
the question, hypothesis, baseline, method, controls, result, failure cases,
claim boundary, and next experiment.

When a decision depends on finding and checking external information, use
[AI Evidence Discovery & Validation](AI_EVIDENCE_DISCOVERY_VALIDATION.md).
It separates discovery, source validation, claim support, uncertainty, and the
decision to act, search again, defer, or escalate.

### Weekly information source review

The repository includes a scheduled, metadata-only source watch for the public
[AI and Information Seeking research site](https://bdlund.github.io/ai-information-seeking/),
the [Claude changelog](https://claude.com/changelog), the
[Intelligence as a Resource repository](https://github.com/sebkrier/intelligence-as-a-resource),
[twin-litmus](https://github.com/kgkazakos/twin-litmus),
[Freehand](https://arxiv.org/abs/2612.02442), and
[Stanford CS 329Z](https://cs329z.stanford.edu/index.html), plus the public
[paper-to-notebook learning article](https://ericmjl.github.io/blog/2026/10/14/agent-assisted-data-science-with-marimo/).
The workflow checks these source pages weekly and opens a draft pull request
only when the observed metadata changes. It records titles, links, hashes,
exposed update dates, and link counts; it does not copy article text or
automatically change course, lab, design-guide, or production content.

The draft review is a proposal, not approval. A human reviewer must validate
scope, freshness, claim support, contradictions, and the smallest useful
follow-up before another repository is changed.

### Harness control versus decision validity

A **harness** is the surrounding workflow that gives an agent tools, prompts,
permissions, limits, state, and evidence capture. A harness controls what the
agent can do and what the run can record. It does not establish whether the
result is valid for the decision.

Keep execution control and decision validity as separate checks:

- execution control asks whether the run stayed within its tools, permissions,
  budget, stopping rule, recovery path, and evidence contract;
- decision validity asks whether the task, evaluator, evidence, and claim
  support the decision being made.

A feature-rich harness can improve observability or recovery while still
producing weak decision evidence. A minimal harness can expose a valid
comparison while still being unsafe for an external action. Compare the
controls and the decision evidence separately.

The [control boundary versus decision validity decision](decisions/control-boundary-vs-decision-validity.md)
provides a concrete failure taxonomy and a synthetic comparison for keeping
control results, task outcomes, evidence status, and final decisions separate.

## Handling ambiguity

When requirements or evidence are incomplete, start with the decision the system must
support and the cost of getting it wrong.

Separate:

- what is known;
- what is missing;
- what is assumed;
- what the system may decide automatically; and
- what requires human review.

Identify which decisions are easy to change and which would be difficult to reverse.
Then choose the smallest test, review step, or negative control that can reduce the
most important uncertainty.

The system should represent uncertainty explicitly. If evidence is missing, stale,
conflicting, or outside the approved boundary, it should refuse, block, or return
`not_evaluated` with a reason rather than silently producing a confident result.

Record the decision, rejected alternative, reason, verification, cost if wrong, and
decision owner.

For data-backed agents, keep the vocabulary separate: [semantic context versus
ontology](decisions/semantic-context-vs-ontology.md) explains why a useful
metadata-backed context layer is not automatically a formal ontology or proof that
an answer is correct.

For the transition from a promising demo to a workflow a team can operate and
defend, use [From demo to durable agent delivery](decisions/demo-to-durable-agent-delivery.md).
It connects decision ownership, system boundaries, harness changes, operational
acceptance, provenance, and reusable learning without turning vendor examples
into universal benchmarks.

## Pattern catalog

### 1. Evidence contract

Define the observable facts required before an agent may claim success. Keep task
outcome, evidence completeness, abstention, authorization, and evaluator validity
as separate dimensions.

Why: one composite score can make an unsafe result look successful because the task
answer was plausible.

Use the [evaluation report vocabulary](REPORT_VOCABULARY.md) when those dimensions
cross repository boundaries. The vocabulary defines meanings, not a mandatory
report schema.

### 2. Refusal as a result

Make abstention a structured outcome. An agent should be able to say that evidence
is missing, stale, from the wrong source, conflicting, or ambiguous, with a reason
that tells the next operator what to repair.

Why: a blank result is often mistaken for a clean result, while a refusal keeps the
uncertainty visible.

### 3. Metadata-only boundary

Pass identifiers, states, counts, hashes, and bounded locations across the public
or CI boundary. Process source bytes in memory and discard them before reporting.

Why: the control can be demonstrated without turning logs, artifacts, or reports
into a second copy of private or copyrighted material.

### 4. Deliberately degraded negative control

For every positive path, add a known-bad path that removes, misbinds, stales, or
fabricates required evidence. The test passes only when the evaluator catches it.

Why: a green test suite proves that checks ran; a caught negative control proves the
checks can fail for the property they are meant to protect.

### 5. Launch-to-field enablement pack

Represent the path from a changing technical capability to field-ready material as
one bounded pack:

- demo;
- hands-on lab;
- quick-reference guide;
- audience;
- source and freshness contract;
- claim-support state;
- usage or learner feedback; and
- human approval state.

Why: a demo that only raises awareness is different from a lab another technical
person can deliver without the author. The contract makes that difference visible.

### 6. Human approval boundary

Keep automated recommendation separate from approval, editing, and publication.
Untrusted claim proposals may enter evidence evaluation, but they cannot authorize
content changes.

Why: generated content can be useful before it is trustworthy. The workflow must
retain that distinction.

### 7. Shared human/agent handoff

When people and agents work on the same Markdown or other editable artifact, keep the
repository or other canonical source — the authoritative copy — as the place where the
accepted version lives. Treat the shared document as a review surface, and record:

See the [shared human/agent handoff decision record](decisions/shared-human-agent-handoff.md)
for the problem, rejected alternative, verification path, and claim boundary.

- the source revision or commit the handoff started from;
- who owns each section;
- which sections an agent may edit and which require a person;
- how competing edits are detected and resolved; and
- whether a person approved the result before it returns to the canonical source.

Comments and a visually clean document are not approval. The handoff is complete only when
the reviewed change has been merged back into the canonical source and its revision is
recorded.

Why: one shared file can remove copy-and-paste drift, but without ownership and revision
identity an agent can consume an older human edit or overwrite work that was already
accepted.

What this proves: the workflow made ownership, revision, conflict handling, and approval
visible for one handoff. It does not prove that the shared document is current, that no
unseen edit exists, or that the approved content is correct outside the declared review.

### 8. Provider-neutral adapter

Keep the agent contract independent from the model provider. Provider adapters
translate into the same bounded evidence shape and carry explicit request, token,
time, and spend ceilings when live execution is permitted.

Why: provider changes should not silently change what counts as safe evidence.

### 9. Self-service path

Every reusable workflow needs one command that another person can run, a positive
example, a failure example, and a statement of what the result does not prove.

Why: a system that only works while its author explains it does not scale quality.

### 10. Feedback-to-revision loop

Record safe usage signals and map them to an action such as retain, clarify, revise,
or retire. Keep the signal separate from the content itself.

Why: scale requires knowing which material is working, where people get stuck, and
what should stop consuming maintenance time.

### 11. Solo-maintainer delivery path

When there is no second reviewer, use explicit scope, deterministic fixtures,
negative controls, boundary scans, release evidence, and documented risk acceptance.
Call it solo review; do not imply that automation is another human.

Why: the absence of a reviewer must not become the absence of a release decision.

### 12. Orchestrator trust boundary

Evaluate the workflow that routes models, delegates work, manages state, requests
approval, retries actions, and joins evidence—not only the model response. The
[orchestrator trust-boundary decision](decisions/orchestrator-trust-boundary.md)
defines the evidence needed for routing, handoffs, approval, external effects,
ambiguous results, fallback, memory, and evaluator scope.

Why: a fallback model, fluent handoff, or local completion flag can hide an
unresolved external action. The workflow must show whether the action was
authorized, what state actually exists, and whether continuation is safe.

### 13. Agent identity and control effectiveness

The [agent identity and control effectiveness decision](decisions/agent-identity-and-control-effectiveness.md)
keeps acting identity, authorization, evidence custody, cross-organization
boundaries, repeated runs, negative controls, and pass-rate denominators
separate. A gateway or policy can constrain execution; it does not by itself
prove that the result is valid for the decision.

Why: a declared control can be misbound, mutable, or evaluated by the same
component that benefits from reporting success.

### 14. Instructor calibration

Use a fixed observer rubric to evaluate technical accuracy, hands-on execution,
live debugging, audience adaptation, and safety behavior. Record stable signals,
not classroom prose, and make missing behaviors produce coaching actions rather
than a passing score.

Why: a train-the-trainer program cannot scale quality if readiness depends on
one person's undocumented memory of what good looked like.

### 14. Transport success is not task success

Record transport status, semantic task outcome, retry count, and bounded usage as
separate observations. A successful request may still return empty context, an
incomplete result, or an outcome that requires escalation. A workflow must not report
success from transport status alone.

Why: dashboards that show only request success can hide the failure that matters to
the person or system waiting for the task to finish.

What this proves: the workflow recorded and evaluated a declared semantic outcome
separately from transport success. It does not prove that the semantic outcome is
correct outside the declared contract.

### 15. Builder--breaker evaluation

Separate the component that proposes or changes a workflow from an independent breaker
that tries to expose a false pass. Keep evaluator validity as its own evidence
dimension, and retain the degraded case that the breaker must catch.

Why: an evaluator that shares the builder's assumptions can approve the same failure
the builder introduced. A second pass is not independent merely because it runs in a
different function.

### 16. Customer-proxy build and defense

Use one fictional stakeholder brief to connect a learner's build, evaluation
evidence, revision, and final defense. The
[customer-proxy build and defense decision](decisions/customer-proxy-build-and-defense.md)
defines the public-safe boundary, the coach/evaluator/reviewer separation, and
the evidence needed before making a bounded recommendation.

Why: a realistic decision and change request can teach judgment without
pretending that a short course provides live customer access or production
readiness.

### 17. Curriculum maintenance packets

When a technical source changes, map the revision to affected concepts,
workshops, labs, and assessments before anyone publishes an update. The
[AI Training Coach curriculum-update workflow](https://github.com/julie-elkins/ai-training-coach/blob/main/curriculum-update.html)
demonstrates the pattern with synthetic autonomy-platform material and keeps
publication unauthorized until human review.

Why: current technical learning is part of the product, but source discovery,
claim support, content revision, and publication are different decisions.

What this proves: the known degraded case was caught by the independent evaluation
path. It does not prove that the breaker will find every future failure.

### 16. Evidence-to-claim discipline

Treat **epistemology** -- what can be justified from evidence -- as part of the system
design. Separate three states:

- **Observed:** what the trace, test, or evaluation directly recorded;
- **Inferred:** what those observations support within the declared task, fixture,
  population, and revision scope; and
- **Unestablished:** what was not tested or cannot be concluded from the available
  evidence.

A successful task can establish that one declared run reached one declared outcome. It
does not, by itself, establish stable behavior under unseen inputs, broad capability,
or the system's internal state. A blocked tool call can establish that the authorization
boundary acted. It does not establish that the model was aligned or that the input was
safe.

Why: a result becomes misleading when an observation is silently promoted into a claim
with a wider scope than the evidence supports. The remedy is to name the observation,
the inference, the assumptions that connect them, and the boundary beyond which the
claim is not established.

What this proves: the review kept observations, scoped inferences, and unresolved
claims separate. It does not prove hidden state, emergent behavior, or generalization
outside the tested conditions.

### 17. Decision reasoning as a teachable artifact

Make the reasoning behind a consequential design choice visible beside the code. A
teachable decision record is not a diary and it is not a claim that one design is
universally correct. It is a compact path another engineer can follow:

1. the problem and the failure if it is designed badly;
2. the alternatives considered;
3. the selected decision;
4. the official guidance or source evidence considered;
5. the implementation and verification that followed; and
6. the cost, limitation, and boundary of the result.

Use the [decision reasoning template](DESIGN_DECISION_TEMPLATE.md). Link each record to
the relevant implementation, test, runnable example, and authoritative source. Keep
the learner-facing explanation in plain language, and keep implementation-specific
details in the repository that actually owns them.

Why: code shows what was built, but a visible decision trail teaches how to reason about
AI engineering under constraints. It also lets a reviewer distinguish an observed test
result from a broader claim about production reliability.

What this proves: the author made the design assumptions, alternatives, verification,
and limits inspectable. It does not prove that the choice is optimal, that every
official recommendation was followed, or that the result generalizes beyond its tested
scope.

### 18. Agent-readable repository lifecycle

When an agent works across sessions, make the repository answer five operational
questions without relying on chat history:

- **Instructions:** Where does a new session start, and which rules must it read?
- **State:** What is the current task, what is complete, what is blocked, and what
  decision or handoff must survive the session boundary?
- **Verification:** Which runnable command produces evidence before the agent may claim
  completion?
- **Scope:** What is the one bounded unit of work, what does "done" mean, and which
  dependencies or exclusions limit it?
- **Lifecycle:** What must be checked at startup, and what clean handoff must be left
  before the session ends?

Typical artifacts include `AGENTS.md` or `CLAUDE.md`, a progress or feature-state file,
a verification entrypoint, and a session-handoff note. These are examples, not required
filenames: the contract is the visible startup path, state, scope, evidence, and handoff.

Why: an agent that cannot reconstruct the task and its evidence from the repository will
re-explore, guess, or declare work complete from memory. The cost is repeated work and
stale decisions being carried into the next session.

What this proves: a fresh session can locate the task, constraints, verification path,
and next step. The presence of those artifacts is **structural evidence** -- evidence
that the parts exist. It does not prove that the harness improves agent behavior.
That stronger claim needs representative before-and-after sessions or controlled replay
with the same task and explicit outcome measures.

### 19. Evaluation layers and interaction scope

Evaluate an agent at more than one scope:

- **Deterministic checks** use fixed rules for exact results, schemas, tool selection,
  parameters, authorization, state, latency, cost, and evidence completeness.
- **Semantic checks** assess meaning and support, such as groundedness, relevance,
  completeness, and unsupported claims.
- **Behavioral checks** assess task completion, refusal, recovery, safety, repeated-run
  consistency, and user or business outcomes.
- **Trajectory checks** inspect the sequence of planning, tool calls, intermediate
  state, retries, and recovery decisions.

Test multi-turn workflows when state or constraints can change across turns. A final
answer can be plausible even when the agent forgot an earlier restriction, used the
wrong tool, repeated an action, or claimed completion before the state changed.
Conversely, a valid trajectory can still produce a bad result when its source evidence
is incomplete.

Choose the least subjective grader that can answer the question. Validate model-based
graders against human-reviewed cases, measure disagreement, and keep `not_evaluated`
separate from `passed`. Interpret scores with the baseline, sample size, uncertainty,
high-risk slices, repeated-run variation, latency, cost, and user outcomes.

The detailed lifecycle and release reasoning are in
[Agent Evaluation and Release](AGENT_EVALUATION_AND_RELEASE.md). The operational
checklist lives in the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness/blob/main/AGENT_EVALUATION_CHECKLIST.md).

The [Evaluation Research Checklist](EVALUATION_RESEARCH_CHECKLIST.md) maps
current benchmark, judge, variance, and agent-interaction research to concrete
design questions. Use it before expanding a benchmark or treating a score as
evidence for a release decision.

The [evaluation workstream crosswalk](EVALS_WORKSTREAM_CROSSWALK.md) maps
failure discovery, trace review, labeling, judge validation, red teaming,
regression, agent comparison, and production monitoring to the repositories,
course, and research artifacts that implement or teach them. It also marks
which lanes are future work rather than current production claims.

The [evaluation team charter](EVALS_TEAM_CHARTER.md) adds responsibilities,
intake, review cadence, escalation, release ownership, health metrics, and a
gap register. It documents how the existing artifacts would operate together
without claiming that a staffed production team or hosted evaluation platform
already exists.

For the teaching and adoption layer, use
[Teaching and Adoption Patterns](TEACHING_AND_ADOPTION_PATTERNS.md). The
reusable strategy cards cover audience calibration, demonstration-first
instruction, failure-driven labs, assessment and feedback, instructor
calibration, and learner adoption evidence. The cards keep learner evidence
separate from delivery signals and keep public teaching examples separate from
private operational material.

For several eligible candidates, use the
[constrained multi-objective evaluation decision](decisions/constrained-multi-objective-evaluation.md):
gate safety, evidence completeness, held-out performance, and repeated-run
stability first, then expose the quality/cost/latency frontier for human review.

For alignment or human-benefit claims, use the
[positive-alignment claim-boundary decision](decisions/positive-alignment-claim-boundary.md):
keep evidence grounding and safe handling separate from uncertainty,
human authority, value conflict, pluralism, correction, and longer-term
human outcomes.

### 20. Validity before scale: the Agentic Benchmark Checklist principle

Treat **construct validity**—whether an evaluation measures the capability it
claims to measure—as a gate before increasing benchmark size or declaring a
ranking. Write down the target decision, the capability being measured, the
environment and tools available, the reference outcome, the case roles, the
known sources of dependence or leakage, and the uncertainty that could change
the decision.

This follows the principle behind the [Agentic Benchmark Checklist (ABC)](https://arxiv.org/abs/2507.02825):
audit the task setup and reward or scoring design before trusting the number it
produces.

Do not treat a larger case count as a repair for an unclear task, an
unreviewed reference, a simulated environment that does not match the target
setting, or an evaluator whose repeatability has not been measured. Keep
benchmark results, workflow evidence, and human or user outcomes as separate
claims.

Why: scale can make a weak measurement look more precise while leaving the
wrong construct untouched. A smaller, well-bounded study can be more useful
when it identifies the decision, failure cost, and evidence needed before
expansion.

What this proves: the evaluation design recorded its target, references,
environment, and limitations before interpretation. It does not prove that
the construct is complete, that the sample represents all users, or that a
benchmark result transfers to production.

### 21. Stateful memory evaluation

Use [Stateful Memory Evaluation](STATEFUL_MEMORY_EVALUATION.md) when an agent
reads or writes durable memory, session summaries, user preferences, or
background-consolidated state.

Compare a baseline with a candidate treatment on fresh and held-out tasks.
Evaluate memory write correctness, memory read correctness, future task outcome,
and state safety separately. Include stale, contradictory, cross-tenant,
unsupported, irrelevant, deletion, and rollback negative controls.

Why: a memory writer can complete successfully while making later tasks worse
or carrying sensitive or stale information into a new decision.

What this proves: the evaluation design made the memory change and its safety
boundary visible for one declared workflow. It does not prove that memory
improves every task or that a provider-specific memory implementation transfers
to production.

### 22. Three evaluation claims before one score

Keep **artifact quality**, **evidence completeness**, and **evaluator
validity** separate:

- artifact quality asks whether the output meets the declared rubric;
- evidence completeness asks whether the required checks actually ran and
  produced sufficient evidence; and
- evaluator validity asks whether the scorer catches seeded false passes and
  agrees with calibrated human judgments.

Also keep the roles distinct: a generator proposes an artifact, a harness runs
the cases and records observable evidence, an evaluator judges against criteria,
and a benchmark compares systems over a declared case set.

Why: a polished output can hide missing evidence, and a passing score can hide
an invalid evaluator. `not_evaluated` is the correct result when required
evidence is missing or invalid; evidence completeness and evaluator validity
are preconditions for trusting an aggregate summary.

See the [separate evaluation claims decision](decisions/separate-evaluation-claims.md)
and the [three evaluation claims teaching strategy](https://github.com/julie-elkins/ai-teaching-strategies/blob/main/strategies/three-evaluation-claims.md).

## How to use this guide

For a new build:

1. Choose the smallest pattern set that changes the design.
2. Write the evidence contract and the failure that would otherwise pass unnoticed.
3. Build one complete vertical path.
4. Add a degraded control before expanding the feature.
5. Keep private or provider-specific material behind an explicit local boundary.
6. Publish the runnable command and the limitation statement.
7. Record the decision, alternative, reason, cost if wrong, and decision owner.
8. Add the decision to the learning path when another engineer could reasonably choose
   a different design.

For coding-agent work that spans sessions, apply the agent-readable repository lifecycle
before adding memory, automation, or multi-agent coordination. Add only the artifacts
needed to make the next session restartable and the completion claim checkable.
9. For an agent evaluation, run the [Agent Evaluation and Release](AGENT_EVALUATION_AND_RELEASE.md)
   lifecycle and complete the [operational checklist](https://github.com/julie-elkins/agent-assurance-harness/blob/main/AGENT_EVALUATION_CHECKLIST.md).

The guide is intentionally not a framework or a scoring system. It is a set of
design decisions that should remain visible when implementation details change.

## Research design guide

Use the [Research Design Guide for AI Systems](RESEARCH_DESIGN_GUIDE.md) when the
deliverable is more than an implementation: a pilot, evaluation study, working paper,
or public research artifact. It explains how to move from a research gap to a
protocol, negative control, reproducible result, and bounded claim.

The current worked example is the
[agent reauthorization study](https://github.com/julie-elkins/llm-eval-validity/tree/main/research/agent-reauthorization).
The executable pilot remains in the
[Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness).

Before choosing a benchmark, evaluator, or release control, use
[Choosing an evaluation layer](EVALUATION_LAYERS.md) to identify whether the
decision is a research conclusion, an application or agent decision, a
production release decision, or a monitoring response. The layers can compose,
but their evidence and claim boundaries should not be collapsed into one score.

For a hands-on external curriculum covering repository harnesses, session continuity,
verification, loops, and graph workflows, see
[Learn Harness Engineering](https://github.com/walkinglabs/learn-harness-engineering).
Its structural audit is useful as a checklist, but its score is not behavioral evidence
that an agent became more reliable.

## Scope

This public guide contains no credentials, private course content, unpublished exam
material, provider prompts, production traces, or internal URLs. The examples point
to public synthetic implementations and official public documentation boundaries.

MIT License.
