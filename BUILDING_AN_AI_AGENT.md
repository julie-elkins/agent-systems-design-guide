# Building an AI agent

This guide describes how to build an AI agent that can be inspected before it
is trusted with consequential work.

An **AI agent** is a system that can interpret a task, choose from available
actions or tools, use evidence, and continue through more than one step. A
**harness** is the surrounding control layer that defines the agent's tools,
permissions, limits, state, evidence capture, and recovery behavior.

The central question is not:

> Can the model produce a plausible answer?

It is:

> What decision or action will this agent support, what evidence is required,
> and what happens when that evidence is missing, stale, conflicting, or
> unauthorized?

This guide is a lifecycle companion to
[Agent evaluation and release](AGENT_EVALUATION_AND_RELEASE.md). That guide
focuses on evaluating and releasing an agent; this guide covers the decisions
that should exist before and during the build.

## First principles: the smallest useful agent loop

Start with the smallest loop that makes the agent's boundary visible:

1. The model interprets a bounded task.
2. The model either returns a response or proposes one permitted tool call.
3. The system checks authorization and the tool schema before the call.
4. The tool returns a bounded result and an evidence receipt.
5. The system decides whether to continue, stop, refuse, or escalate to a person.

This is a teaching mechanism, not a production architecture. A **tool boundary**
is the checked interface between the agent and an action or source. A **stopping
condition** is the rule that ends the loop when the task is complete, evidence is
missing, a limit is reached, or a human must decide. An **evidence receipt** is a
small record of what was checked; it is not the raw prompt, tool payload, or
provider output.

For a learner, the useful artifact is a one-page loop record that names the task,
allowed tool, authorization state, observed result, stopping condition, and what
the example does not prove. Route evaluation, cost, rollback, and production
trust questions to [Agent evaluation and release](AGENT_EVALUATION_AND_RELEASE.md)
and the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness).

## 1. Define the job before choosing the model

Write down:

- who uses the agent;
- the task or decision it supports;
- the failure that would cost the most;
- what the agent may answer, recommend, or do;
- what it must refuse;
- what requires human approval; and
- what another person must be able to inspect or reproduce.

Do not start with a general-purpose chatbot if the actual need is a bounded
learning coach, evaluator, research assistant, or workflow worker. A narrower
contract makes the evidence and failure boundary testable.

### Minimum build record

Use this record before implementation:

| Field | Required question |
| --- | --- |
| User | Who is allowed to call the agent? |
| Job | What bounded task does it perform? |
| Decision | What decision could its result influence? |
| Failure cost | What happens if the result is wrong or overconfident? |
| Allowed result | What counts as a useful answer or action? |
| Refusal result | What must it decline, block, or escalate? |
| Human gate | Where must a person approve, edit, or decide? |
| Evidence | What must be visible before success can be claimed? |
| Rollback | How can the change be disabled or reversed? |

## 2. Set the evidence and source boundary

For every source that can change an answer or action, record:

- owner and permitted purpose;
- URL, revision, or time window;
- freshness expectation;
- access and retention rules;
- what claims the source supports;
- what it does not support; and
- what happens if it is missing, stale, or contradictory.

**Retrieval-augmented generation (RAG)** means retrieving source material before
asking a model to generate an answer. RAG can improve grounding, but retrieval
alone does not prove that the generated answer is correct. The system must
separate:

1. source retrieval;
2. source-to-claim support;
3. answer quality; and
4. the decision the answer is allowed to influence.

For public systems, prefer reviewed source identifiers, citations, hashes, and
bounded summaries over copying private or copyrighted source bodies into logs or
published artifacts.

## 3. Design the agent and tool boundary

Give each agent or worker one responsibility that can be described in one
sentence. A **tool** is a bounded capability the agent can call, such as
retrieving an approved document or running a test. Define each tool's:

- input schema;
- output schema;
- authorization requirement;
- data classification;
- timeout and retry behavior;
- side effects;
- refusal conditions; and
- evidence returned with the result.

Apply least privilege: grant only the permissions required for the declared
task. Keep credentials and provider keys on a secured server-side path, never
in browser code or a static site.

Do not give an agent a tool merely because the model might find it useful. Each
tool expands the failure surface, so the design should state what risk the tool
removes and what new risk it introduces.

## 4. Map the orchestration

**Orchestration** is the layer that routes work between the agent, tools,
workers, state, retries, and approvals. Draw the dependency graph before
writing prompts or implementation code.

The graph should show:

- the orchestrator and each worker responsibility;
- typed inputs and outputs at every handoff;
- sequential dependencies;
- independent work that can run in parallel;
- the join point where evidence is assembled;
- upstream failures that must stop the run;
- lateral failures that can be reported as unavailable; and
- every human approval gate.

Use structured files or records for shared state instead of relying on hidden
conversation memory. Make workers idempotent—safe to retry with the same input—
and log each hop with bounded metadata.

The [orchestrator trust-boundary decision](decisions/orchestrator-trust-boundary.md)
is the companion reference for multi-step workflows. If a project uses a
separate orchestration standard, link the project-specific equivalent.

## 5. Make uncertainty and refusal first-class results

An agent should distinguish:

- `completed`: the required evidence and contract checks passed;
- `failed`: the required evidence was present but the declared rule failed;
- `blocked`: authorization or a safety control prevented continuation;
- `not_evaluated`: required evidence was missing or invalid;
- `refused`: the request was outside the allowed boundary; and
- `escalated`: a person must interpret or approve the next step.

Do not convert a missing citation, unsupported source, timeout, or unavailable
tool into a confident answer. A refusal should explain the boundary and the
next safe action without exposing credentials, private content, or internal
policy details.

## 6. Build evaluation before release

Create a versioned evaluation set with:

- normal supported tasks;
- unsupported questions;
- misconceptions;
- stale or conflicting sources;
- tool failures;
- authorization failures;
- expected refusals;
- human-review escalations;
- cost, latency, and timeout cases; and
- deliberately degraded negative controls.

A **negative control** is a known-bad case that should fail or escalate. It
tests whether the control can catch the failure it claims to cover.

Evaluate the full path, not only the final text:

- source selection;
- citation identity and support;
- tool choice and arguments;
- intermediate decisions;
- retries and fallback;
- state changes;
- final result;
- refusal or escalation behavior; and
- evaluator validity.

Use the [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness)
for executable controls and the [LLM Eval Validity](https://github.com/julie-elkins/llm-eval-validity)
work for questions about whether the measurement supports the decision.

## 7. Keep human approval separate from automation

Automation may retrieve evidence, compare results, draft a recommendation, or
identify a likely failure. It must not silently become the approver.

Place a human checkpoint before:

- publication or release;
- changes to a consequential record;
- external communication;
- spending or resource expansion;
- learner, hiring, financial, safety, or access decisions; and
- any action that is difficult to reverse.

Record the reviewer, revision, evidence considered, decision, and unresolved
uncertainty. A successful automated check is evidence for review; it is not
approval by itself.

## 8. Secure the live path

When a model-backed agent is exposed beyond a local experiment:

- keep provider credentials server-side;
- authenticate named reviewers and restrict public learners separately;
- validate and bound request size;
- allow only approved sources and tools;
- prevent arbitrary URLs, uploads, and code execution unless separately
  designed and tested;
- apply rate, concurrency, latency, and spend limits;
- use a durable budget ledger when a reservation must survive retries or
  multiple workers;
- keep telemetry metadata-only where possible;
- define retention and deletion behavior; and
- provide a kill switch and rollback path.

Public learner access should be a separate route or policy boundary from a
private reviewer route. The two audiences have different authorization, abuse,
privacy, and cost assumptions.

## 9. Release in phases

Use a staged path:

1. deterministic offline behavior;
2. synthetic evaluation and negative controls;
3. authenticated private trial;
4. metadata-only smoke testing;
5. bounded public learner route, if justified;
6. monitored expansion only after new evidence and human approval.

At each phase, state:

- what is enabled;
- who can call it;
- the budget and stop condition;
- the evidence collected;
- the known limitations;
- the rollback command or control; and
- who owns the next decision.

An application-level cutoff is useful but is not the same as an account-level
budget. Use both when cost matters: the application stops making reservations,
while the cloud-account budget provides an independent warning or ceiling.

## 10. Observe, teach, and maintain

Record enough metadata to answer:

- which revision ran;
- which route and audience called it;
- which sources and tools were selected;
- whether a refusal or escalation occurred;
- latency, cost, timeout, and error state;
- whether human review was required; and
- what evidence was unavailable.

Do not store more than the decision requires. Convert reviewed failures into
bounded regression cases. Keep public examples, development cases, regression
cases, and held-out evaluation cases separate.

For a learner-facing agent, expose:

- the learning objective;
- approved source and citation behavior;
- supported and unsupported question examples;
- the evaluation report;
- the human-review boundary;
- the cost and privacy boundary; and
- what the learner should do when the coach refuses.

### Curriculum maintenance is a separate decision

When a technical product changes, do not let a source update silently become a
published lesson update. Record the previous and current source revisions,
identify the affected concepts, workshops, labs, and assessments, rerun the
relevant evaluation cases, and create a human-review packet.

The update packet should distinguish:

- `needs_review`: the source is approved and affected learning material is
  identifiable;
- `not_evaluated`: the source is stale, conflicting, or missing evidence; and
- `refused`: the source is outside the approved boundary.

The packet may recommend what to inspect next, but it must not authorize
publication. Identifying a likely change is evidence for review, not the
decision to release it.

The public [AI Training Coach curriculum-update workflow](https://github.com/julie-elkins/ai-training-coach/blob/main/curriculum-update.html)
demonstrates this with synthetic autonomy-platform material. It does not fetch
live documentation or use proprietary product content.

## 11. State the claim boundary

Every release note, portfolio page, and evaluation report should say what the
evidence proves and does not prove.

A bounded test can show that a declared case behaved as expected. It does not
automatically prove:

- general model quality;
- correctness outside the approved sources;
- production readiness;
- safety for every user or domain;
- learner, customer, or business impact;
- absence of undiscovered failure modes; or
- job performance.

## Worked example: AI Training Coach

The portfolio's [AI Training Coach](https://julie-elkins.github.io/agent/training-coach.html)
demonstrates this pattern with reviewed public technical sources, citations,
unsupported-question refusal, misconception handling, a C++ learning module,
synthetic evaluation, and a bounded server-side model path.

Its [evaluation report](https://julie-elkins.github.io/agent/training-coach-evaluation.html)
shows the offline cases, while the
[lessons-learned report](https://julie-elkins.github.io/agent/training-coach-trial.html)
records what changed after live testing. These pages intentionally do not claim
that a passing case establishes universal model correctness.

The standalone [C++ debugging lab](https://github.com/julie-elkins/ai-training-coach/tree/main/labs/cpp-debugging)
adds a small executable learning artifact: a deliberate bug, a corrected
implementation, and representative tests. It demonstrates a reviewable
example, not production autonomy engineering readiness.

### Remember

Design the decision and failure boundary before the prompt.

### Try next

Write one supported case, one unsupported case, and one negative control for
the smallest agent you can safely run.

### Inspect

Read the intermediate evidence, refusal state, unavailable state, and human
review state—not only the final answer.

### Do not infer

Do not infer production readiness or general competence from a plausible answer,
a citation, or a green test suite alone.
