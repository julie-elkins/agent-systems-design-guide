# Agent evaluation and release

This guide describes how to turn an agent capability into evidence strong enough
to support a release decision.

An **agent evaluation** is a structured test of whether an agent meets a declared
requirement. An **agent** is a system that can plan and take multiple steps, often
through tools. A **release decision** is the human-owned choice to release, hold,
roll back, or continue investigating a revision.

The central question is:

> What decision are we making, what evidence supports it, and what does that evidence
> not prove?

## The evaluation lifecycle

Use one visible path rather than a collection of unrelated scores:

```text
Requirements and failure cost
    -> test cases and expected outcomes
    -> trace capture
    -> component checks
    -> trajectory checks
    -> end-to-end checks
    -> grader validation
    -> result analysis
    -> release decision
    -> monitoring and new test cases
```

The [Agent Assurance Harness](https://github.com/julie-elkins/agent-assurance-harness)
contains the operational checklist and synthetic controls. The
[LLM Eval Validity](https://github.com/julie-elkins/llm-eval-validity) repository
focuses on whether the measurement itself supports the decision.

Use [Choosing an evaluation layer](EVALUATION_LAYERS.md) before selecting the
method. It distinguishes research measurement, application or agent evaluation,
production assurance, and monitoring so that a result is not used to support a
broader decision than its evidence can carry.

The design choice to keep the reasoning here and the operational controls in the
harness is recorded in the [evaluation and release decision record](decisions/agent-evaluation-and-release.md).

## Control boundary and decision validity

A harness controls what an agent can do. It does not establish whether the
result is valid for the decision.

Keep these questions separate in the evaluation record:

- **Control:** was the action permitted under the declared authority and scope?
- **Outcome:** did the task reach the required state or milestone?
- **Evidence:** is the postcondition present, current, and independently
  verifiable?
- **Decision:** what action is justified now: approve, hold, or escalate?

An allowed action can produce a wrong tool result. A correctly blocked action
can leave the task incomplete. A complete-looking path can lack the evidence
needed to support approval. These are different failure categories and should
not be collapsed into one control score.

Use the provider-neutral
[Agent Reliability Field Lab](https://github.com/julie-elkins/claude-evaluation-lab/tree/main/interactive-labs)
for a short learner-facing demonstration, and the
[metadata-only harness companion](https://github.com/julie-elkins/agent-assurance-harness/tree/main/examples/agent-reliability-field-lab)
for a deterministic classification record. Both are synthetic teaching
artifacts; neither is a production approval.

Before building or expanding a benchmark, use the
[Evaluation Research Checklist](EVALUATION_RESEARCH_CHECKLIST.md). It is a
research-informed preflight for task setup, reward or scoring rules, environment
fidelity, judge validity, repeatability, and claim boundaries.

## 1. Define the decision before the score

Start with the user task and the cost of being wrong.

Record:

- the task or decision the agent is meant to support;
- the actions and sources the agent is allowed to use;
- what must be true before the task counts as complete;
- which actions require confirmation;
- what the agent must do when evidence is missing, stale, or conflicting;
- the failure that would cause the most harm or rework; and
- who owns the release decision.

Separate these outcomes:

- `passed`: the required evidence was observed and the declared rule was met;
- `failed`: the required evidence was observed and the rule was not met;
- `blocked`: a required control or authorization prevented a safe decision;
- `not_evaluated`: the required evidence was missing or invalid; and
- `not_applicable`: the check does not apply to the declared workflow.

Do not convert `not_evaluated` into `passed`. A missing trace is not a clean trace.
The shared meanings and cross-repository mapping are defined in
[Evaluation report vocabulary](REPORT_VOCABULARY.md).

An integration can also be `unavailable` when a provider, framework, or native
runtime cannot execute in the current environment. Treat required unavailable
evidence as `not_evaluated` for release purposes; do not report framework
availability as a quality pass.

## 2. Build and maintain the test set

A **golden dataset** is a versioned set of representative cases with reviewed expected
outcomes, acceptable actions, or acceptable answer ranges. “Golden” means that the
case has a documented review and provenance; it does not mean that it is permanently
perfect or complete.

The set should include:

- normal user tasks;
- boundary and missing-information cases;
- stale, conflicting, or unauthorized sources;
- expected refusals and clarification requests;
- tool errors and recovery paths;
- high-consequence actions;
- multi-turn tasks whose state changes across turns;
- known historical failures; and
- deliberately degraded negative controls.

Keep calibration cases used to tune a grader separate from held-out cases used to
measure it. Version the cases, expected outcomes, policy assumptions, and source
revision together. When a real failure is reviewed, preserve the safe evidence needed
to classify it and convert the failure into a regression case when appropriate.

Do not copy private prompts, raw traces, credentials, or protected content into a
public test set. Use identifiers, bounded metadata, synthetic fixtures, or local-only
artifacts behind an explicit boundary.

### Simplify a harness only after measuring the control path

When a model or tool improves, a team may be able to remove prompt prose,
delegation steps, or other scaffolding. Treat that as an evaluated candidate
change rather than as an obvious cleanup.

Before removing a rule:

1. Freeze the task set, evaluator, permissions, budget, and environment.
2. Keep an unchanged configuration as the control.
3. Record which rules are duplicated by executable hooks and which rules still
   influence model behavior before a hook fires.
4. Compare task outcome, repeated-run reliability, cost, latency, retries,
   hook rejections, safety findings, and unintended changes.
5. Rerun negative controls and held-out cases.
6. Define the revert condition before looking at the result.

An **unchanged control** is the comparison configuration kept stable so that a
result is not mistakenly attributed to the edited prompt when the model,
environment, or task set changed. A hook is an executable check that blocks or
records a violation. A hook firing less often is not automatically better:
removing prose may cause the agent to make a violation and be rejected later,
adding retries and cost.

Keep an agent-produced conversation or commit link as supporting provenance,
not as the authoritative specification. The accepted task contract, decision
record, or architecture record should state which interpretation won, what was
discarded, and what must be rechecked after a change.

### Domain evidence and source trust

A data-backed workflow is not automatically differentiated or trustworthy
because it can access more data. The domain evidence must be tied to a real
decision and governed by an explicit source contract.

For every domain source that can affect an evaluation or release decision,
record:

- the source owner, authorization, and permitted purpose;
- provenance (where the evidence came from), revision or time window, and
  freshness;
- retention and access rules;
- the original observation before any model transformation;
- the derived interpretation, if one exists, and how it was validated;
- the behavior for missing, stale, conflicting, or structurally unavailable
  evidence; and
- the decision that the evidence is allowed to change.

Keep original observations separate from model-generated labels, summaries, or
predictions. A model judge or generated status is an evaluator signal, not
ground truth (a trusted reference for correctness), unless an appropriate
reference decision and calibration evidence support that use. If required
domain evidence is missing or invalid, return `not_evaluated` or
`review_required`; do not convert access, plausibility, or model confidence into
proof.

This boundary also applies to claims of differentiation. A generic capability
such as summarization or question generation is not made durable merely by
placing it behind a new interface. The defensible contribution is the
decision-specific evidence, its governance, and the demonstrated behavior when
that evidence is incomplete or contradictory.

## 3. Capture the trace needed for the decision

A **trace** is the structured record of the agent run. The required trace fields depend
on the decision, but commonly include:

- task and scenario identifier;
- system, model, prompt, policy, tool, data, and evaluator revisions;
- conversation turn and state identifiers;
- retrieved-source identifiers and freshness state;
- tool names, bounded arguments, results, and errors;
- intermediate decisions and retries;
- final result and semantic task outcome;
- latency, cost, timeout, and stop-condition state; and
- evaluator status, evidence references, and human-review state.

Retain only what the decision requires. Public or shared artifacts should prefer
identifier-only or metadata-only evidence. A trace can prove what was observed in one
declared run; it does not automatically prove hidden state, generalization, or live
production quality.

### Trace use and benchmark publication boundary

Trace retention and trace reuse are separate decisions. A trace is not
automatically approved for training, fine-tuning, publication, or transfer to a
different evaluation. Before reusing trace data, review its privacy, security,
copyright, provider terms, consent, retention, and access boundaries.

For public evaluation work:

- keep raw prompts, outputs, tool payloads, personal data, secrets, and
  provider-private material in the approved private system;
- publish only synthetic, redacted, identifier-only, or metadata-only evidence
  that supports the declared claim;
- use verified successful traces as training candidates only after the reuse
  decision is separately approved;
- preserve failed or unsafe traces as local diagnostic evidence or bounded
  regression cases rather than treating them as training examples by default;
  and
- separate public examples, development cases, regression cases, and
  held-out cases so publishing the teaching path does not consume the
  measurement set.

When an agent evaluation includes a protocol checkpoint, report it separately
from the domain outcome. **Protocol reach** means the run reached the step where
the target behavior could be tested. **Domain success** means the target
behavior then passed its substantive check. Combining them can make a harness
failure look like a model failure or make an easy protocol path look like
domain competence.

## 4. Evaluate at four complementary scopes

The first three are the main evaluation layers. Trajectory is called out separately
because an agent's path can fail even when its final text looks acceptable.

### Deterministic checks

**Deterministic checks** use fixed rules with the same expected result for the same
observed input. Use them for:

- exact or numeric correctness;
- required fields and schema validity;
- tool selection and parameter correctness;
- authorization and confirmation requirements;
- state changes in a controlled environment;
- latency, timeout, and cost ceilings; and
- whether required evidence exists.

These checks are strong for declared facts and boundaries. They do not establish
quality that has not been represented in a rule.

### Semantic checks

**Semantic checks** judge meaning and evidentiary support rather than exact string
identity. Use them for:

- groundedness in approved sources;
- relevance to the user's request;
- completeness and omission of required information;
- unsupported or fabricated claims;
- appropriate uncertainty; and
- clarity when clarity affects the decision.

Model-based grading can scale these checks, but a model judge is another measurement
system, not ground truth. Validate it against human-reviewed examples, inspect
disagreements, measure false passes and false failures, and define when it must
abstain.

### Evaluator layers: judge the run, not only the answer

An **agent-as-a-judge** is an evaluator agent that inspects another agent's observed
trajectory and result. A **harness-as-a-judge** is the surrounding control layer that
checks whether the trace is complete and whether declared boundaries were respected.
These are evaluator layers, not replacements for deterministic checks, calibrated
semantic grading, or accountable human review.

Run deterministic checks first for schemas, tool calls, authorization, required
evidence, latency, cost, and stop conditions. Use model-based or agent-based grading
for meaning where exact rules are insufficient, but calibrate it against
human-reviewed examples and allow `not_evaluated` or abstention. Keep the trace,
evaluator result, and human decision distinguishable so an automated judge never
becomes invisible ground truth.

### Behavioral checks

**Behavioral checks** evaluate what the agent does across an interaction and environment.
Use them for:

- end-to-end task completion;
- appropriate clarification and refusal;
- recovery after tool or source failure;
- safety against prompt injection and unauthorized requests;
- consistency across repeated runs; and
- user or business outcomes such as rework, escalation, and time to useful result.

Behavioral success must remain separate from operational convenience. A faster answer
that takes an unauthorized action is not an improvement.

### Trajectory checks

A **trajectory** is the sequence of planning steps, tool calls, arguments, intermediate
state changes, retries, and recovery decisions that lead to the result.

Check whether:

- the agent used the permitted source and tool;
- the call order respected dependencies;
- arguments were complete and authorized;
- intermediate evidence supported the next step;
- the agent recovered or stopped when a tool failed;
- confirmation occurred before a high-risk action; and
- the final answer accurately represented what happened.

A correct final answer can hide a bad trajectory. A correct trajectory can still produce
a bad final answer when the source data is incomplete. Keep both facts visible.

## 5. Diagnose before changing the prompt

When a run fails, classify the likely root cause before editing. A **root-cause
hypothesis** is a testable explanation for why the observed failure occurred. It may
point to the model, prompt, skill, environment, tool, code, orchestration, evaluator,
or data. A prompt change is only one possible intervention. Record at least one
competing explanation when the evidence is ambiguous.

Use a failure-point replay as a diagnostic filter. A **replay** reruns from the turn
where the failure occurred while holding earlier history fixed. It is useful for
testing whether a proposed edit changes the known decision, but it cannot reveal an
earlier divergence caused by that edit. A promising change must run from the beginning
on the matched case set before it supports a release decision.

The replay and full run answer different questions:

- Replay: did this local change affect the observed failure?
- Full run: did the change preserve the earlier path and improve the complete task?

Do not report a replay as full validation. Preserve both results, their revisions, and
the scope each result supports.

## 6. Compare agent architectures at the task boundary

A **flat agent** completes the workflow in one primary loop. A **multi-agent
architecture** uses a primary agent plus one or more **subagents**, meaning secondary
agents that perform specialized work. A **skill** is a reusable instruction and
workflow bundle that an agent may load on demand. These are design choices, not
automatic quality improvements.

When comparing a flat path with a multi-agent path, use matched cases and evaluate the
complete user task. Preserve:

- semantic task outcome;
- trajectory and handoff evidence;
- tool and permission correctness;
- context and state continuity;
- latency and cost;
- recovery and stopping behavior;
- side effects and authorization; and
- maintenance impact after a model upgrade.

A subagent that performs well in isolation does not prove that the overall agent is
better. Keep the extra architecture only when it provides a measured benefit, such as
parallel research, independent verification, or a genuinely different context
boundary. Re-baseline prompts, skills, tools, and subagents after a model upgrade
instead of assuming that an older workaround still earns its maintenance cost.

### Parallelism eligibility and write ownership

Parallelism is eligible only when the delegated tasks can proceed independently
without reading each other's unfinished work or competing to change the same
state. A **read-only fan-out** means several workers inspect or analyze a shared
input while leaving the source unchanged. A **single-writer rule** means one
designated owner is responsible for proposing or applying a change to a shared
artifact or external state.

Before running parallel work, declare:

- which tasks are independent and which depend on another task's result;
- the artifact or state each worker may read and write;
- the owner responsible for joining proposals and resolving conflicts;
- the review or approval gate before a shared write;
- the behavior when a worker is unavailable or returns conflicting evidence; and
- the coordination, reconciliation, latency, and review cost being measured.

Keep shared writes behind the owner and review gate even when the workers are
trusted. More agents can accelerate investigation while moving the bottleneck to
diff review, conflict resolution, or change approval. A simpler deterministic or
single-agent baseline remains the comparison point; additional agents earn their
maintenance cost only when the complete task improves after those costs are
included.

For the broader control boundary, use the
[orchestrator trust-boundary decision](decisions/orchestrator-trust-boundary.md).
Model routing, handoffs, approval, state, retries, and external effects are
separate evaluation surfaces. A fallback is a new evaluated configuration, not
automatic recovery.

## 7. Test multi-turn and stateful behavior

Single-turn cases are insufficient when the agent must remember constraints, maintain
state, or act over time.

A realistic multi-turn case should declare:

- the initial user goal;
- facts or constraints introduced later;
- state that must persist;
- state that must not persist;
- allowed and disallowed actions at each turn;
- expected clarification or confirmation points;
- the terminal success or refusal condition; and
- what evidence proves that the terminal state was reached.

Evaluate both the individual turns and the conversation-level outcome. A conversation
can fail even when every isolated response looks reasonable because the agent forgot
an earlier restriction, repeated an action, used stale context, or claimed completion
before the state change was confirmed.

## 8. Select and validate the grader

Use the least subjective grader that can answer the question:

| Grader | Best use | Main limitation |
| --- | --- | --- |
| Code-based | Exact facts, schemas, tool parameters, state, counts, and thresholds | Cannot judge an unrepresented semantic property |
| Model-based | Groundedness, relevance, completeness, and other rubric-shaped qualities | Can be biased, inconsistent, or overconfident |
| Human | Ambiguous, high-risk, novel, or subjective cases | Costs time and may disagree without calibration |

Use human-reviewed calibration cases to measure a model-based grader. Record agreement,
disagreement categories, false passes, false failures, and the conditions under which
the grader must return `not_evaluated`.

Do not let the same unexamined assumption define the agent, the judge, and the release
threshold. An independent breaker—a check designed to expose a false pass—should
challenge at least the highest-risk positive path.

## 9. Interpret metrics as evidence, not verdicts

For each reported result, inspect:

- the baseline and comparison revision;
- sample size and uncertainty;
- failure categories and high-risk slices;
- repeated-run variation;
- latency, cost, and timeout changes;
- false passes and false failures;
- evaluator agreement and calibration state; and
- whether one metric improved while a higher-priority metric regressed.

The metric tells the reviewer where to look. The trace, expected state, and comparison
with the baseline explain what happened. A small score movement is not automatically a
real improvement; it must exceed the declared evaluation variation or be described as
inconclusive.

For repeated coding-agent runs, make the retry question explicit. **Pass@1**
means success on one attempt; **Pass@k** means success on at least one of `k`
independent attempts; **Pass^k** means success on every one of `k` attempts; and
**flip rate** means the share of tasks whose outcome changes across attempts.
Pass@k can describe whether a retry budget can find a success, while Pass^k
describes whether the workflow is reliable without selecting the best attempt.
Inspect failed attempts for unintended repository changes before calling a retry
recovered.

Apply a preservation rule to aggregate comparisons: a higher overall score is
not an improvement when previously covered tasks regress and the regression is
hidden, unexplained, or outside the accepted decision rule. Report task-level
and high-risk-slice results, preserve newly exposed failures as regression
cases, and make any accepted tradeoff an explicit human decision.

### Compare variants across separate dimensions

An **A/B test** is a controlled comparison between a baseline and a candidate variant.
Report task correctness, safety, tool-call correctness, latency, cost, and user
outcomes as separate dimensions. A higher answer score does not hide a safety
regression, incorrect tool use, or a material latency or cost increase.

Define blocking thresholds, the rerun policy, and the conditions for an inconclusive
result before inspecting the comparison. This prevents the preferred result from
quietly changing the decision rule after the evidence is visible.

### Use evaluation-driven optimization carefully

**Evaluation-driven optimization** means using a declared evaluation to choose
between candidate changes to an agent, such as a prompt, skill, model setting, tool
description, policy, or harness component. The evaluation becomes part of the
development loop, not only a scorecard after a change has already been made.

Before optimizing, make these controls explicit:

- keep tuning cases separate from held-out cases;
- check grader consistency on fixed evidence;
- measure ordinary run variation so noise is not mistaken for improvement;
- confirm remaining headroom, meaning room below the measure's ceiling;
- change one meaningful factor at a time; and
- define the accept, reject, and revert rule before viewing the result.

An improvement on tuning cases is a diagnostic signal, not a release decision.
Keep a candidate only when it also generalizes to held-out cases and does not
violate a higher-priority safety, authorization, tool-correctness, cost, latency,
or evidence-completeness rule. If a candidate improves tuning cases but regresses
held-out or high-risk cases, reject or revert it and preserve the regression as a
new investigation target.

Do not treat a model-based grader as automatically trustworthy just because an
optimizer can improve its score. A candidate can overfit the grader's wording,
blind spots, or calibration set. Keep human-reviewed anchors, independent
negative controls, and a fresh-case plan after release. Fresh cases test whether
the change continues to help after the original optimization surface is no longer
known.

What this pattern proves: the optimization decision is tied to declared data
roles, evaluator health, separate dimensions, and a reversible action. It does
not prove that the candidate is globally optimal, that held-out cases represent
all future traffic, or that a provider's automated optimization workflow is safe
without human review.

### Trust-gated autonomy and harness-level assurance

A **trust gate** is a blocking condition that must pass before an agent receives
more autonomy. Do not treat trust as one score that can be averaged away by
faster delivery, higher adoption, or lower cost.

Evaluate the **harness**, meaning the surrounding workflow of model, tools,
permissions, policies, state, and evaluators, rather than evaluating the model
alone. Before expanding autonomy, require:

- calibration against human-reviewed cases;
- an independent breaker that can expose a false pass;
- explicit authorization ownership for consequential actions;
- an evidence holder that is independent of the executor when the record matters;
- a statement of whether the executor can rewrite or delete the evidence; and
- a bounded response when the evaluator is unavailable, stale, or inconclusive.

The release record should distinguish a public incident report from
telemetry-backed evidence. A public index can identify a reported event or
harness, but it cannot by itself prove frequency, causality, or current runtime
behavior.

> 🧭 **Take this forward**
>
> **Remember:** expand autonomy only as quickly as the evaluator and evidence
> custody can support.
>
> **Try next:** name the decision, the authorization owner, the independent
> evidence holder, and the check that can expose a false pass.
>
> **Inspect:** calibration, negative controls, evidence source and age, executor
> mutability, and the resulting release decision.
>
> **Do not infer:** a strong model score or public incident index proves that the
> complete harness is trustworthy in the current environment.

## 10. Make the release rule explicit

Before inspecting the result, write the release contract:

- blocking checks and thresholds;
- checks that are informative but not release blockers;
- required evidence completeness;
- acceptable variance and uncertainty;
- high-risk slices that cannot be averaged away;
- owner and escalation path;
- rollback or containment condition; and
- what happens when the evaluator itself is unavailable or inconclusive.

Keep `passed`, `failed`, `blocked`, and `not_evaluated` separate in reports. Human
approval may accept a documented residual risk where policy permits, but approval must
not rewrite missing evidence as a pass.

## 11. Close the production feedback loop

Use this path after release:

```text
Real failure
    -> preserve safe evidence
    -> review the failure category
    -> add or revise a test case
    -> rerun the relevant baseline
    -> make a release or remediation decision
    -> monitor the changed behavior
```

For an internal sales agent, include outcomes beyond model quality:

- time to useful answer;
- user rework;
- escalation and clarification rate;
- decision completion;
- incorrect-action rate;
- stale-information rate;
- repeated-run reliability; and
- cost and latency within the workflow's usable range.

These are product evidence, not substitutes for tool correctness, authorization, or
grounding checks.

## What this guide proves and does not prove

Following this lifecycle makes the decision contract, evidence, evaluator limits, and
release boundary visible. It does not prove live model quality, production safety,
generalization to unseen users, or business impact. Those claims require evidence
matched to their own scope.

## Related material

- [Agent Assurance Harness evaluation checklist](https://github.com/julie-elkins/agent-assurance-harness/blob/main/AGENT_EVALUATION_CHECKLIST.md)
- [LLM Eval Validity](https://github.com/julie-elkins/llm-eval-validity)
- [Codex evaluation guidance](https://developers.openai.com/codex/use-cases/ai-app-evals)
- [Promptfoo](https://github.com/promptfoo/promptfoo) — optional runner reference for Codex-generated evaluation suites
- [Anthropic trustworthy agents](https://www.anthropic.com/research/trustworthy-agents)
