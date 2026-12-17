# AI Evidence Discovery & Validation

Use this guide when a person or agent must find information and use it to
support a decision. **Discovery** means locating potentially relevant sources.
**Validation** means checking whether those sources are relevant, current,
within scope, and sufficient to support the claim being made.

The goal is not to collect the largest reading list or produce the most
confident answer. The goal is to make the path from question to decision
inspectable:

```text
decision -> search plan -> candidate sources -> verified claims -> bounded action
```

## 1. State the decision before searching

Write down:

- the decision the evidence must support;
- the cost of getting the decision wrong;
- the claims that must be established;
- the source types that are allowed;
- the freshness or revision boundary;
- the conditions that require more searching, abstention, or human review; and
- what the process must not claim.

This prevents a search from becoming an unbounded collection exercise. A source
can be interesting without being decision-relevant.

## 2. Plan discovery as a set of questions

Use more than one search path when the decision is consequential:

1. **Direct search:** look for the source that should answer the question.
2. **Alternative search:** look for a different source type or independent
   explanation.
3. **Disconfirming search:** look for evidence that would make the provisional
   conclusion wrong.
4. **Gap search:** identify what remains unanswered or outside the source scope.

Record the query, source class, date, and reason each path was used. Search
ranking or popularity is a discovery signal, not evidence of correctness.

## 2.1 Use ecosystem catalogs as discovery inputs

Community catalogs and example repositories can help identify patterns,
providers, tools, and teaching examples. Treat them as discovery inputs, not
evidence that an application is reliable, safe, production-ready, or
appropriate for a course.

For each example selected from a catalog, record:

- the task or decision it supports;
- provider, framework, tools, data, memory, and permissions;
- how success is defined;
- what trace or evidence is available;
- the failure and recovery path; and
- what the example does not establish.

Popularity, stars, breadth, or a polished demo may justify inspection. They do
not replace controlled evaluation, source validation, or evidence matched to
the decision. The smallest useful follow-up is often to run one example under
a fixed task and rubric, then compare its observed evidence with the claim
being made.

## 3. Validate the source before using it

For every candidate source, record:

| Field | Question |
| --- | --- |
| Identity | What is the title, owner, URL or identifier, and revision? |
| Scope | What does the source cover, and what does it leave out? |
| Currency | When was it published or updated, and does that matter here? |
| Authority | Why is this source appropriate for this decision? |
| Independence | Is it independent of the claim, system, or vendor being assessed? |
| Access | Can another reviewer inspect the same source? |
| Status | Is it discovered, reviewed, official, stale, conflicting, or unavailable? |

Do not collapse these fields into a single trust score. A current source can be
out of scope; an authoritative source can be stale; and several sources can
repeat the same unsupported claim.

## 4. Validate claims, not just citations

Create a claim–evidence table before writing the conclusion:

| Claim | Evidence reference | Support | Scope or conflict | Decision effect |
| --- | --- | --- | --- | --- |
| The claim to be made | Source and revision | Supported, partial, or unsupported | Limitation or disagreement | Act, search, defer, or escalate |

**Citation entailment** means that the cited source actually supports the
claim, not merely that the source discusses a related topic. Check whether the
claim overstates the source, leaves out a limiting condition, or combines
multiple claims under one citation.

## 5. Preserve uncertainty and stopping rules

Use explicit result states:

- `supported`: the required claim is supported within the declared scope;
- `partial`: some required evidence is present, but an important condition is
  unverified;
- `conflicting`: credible sources disagree and the disagreement affects the
  decision;
- `insufficient`: the available sources do not support the required claim; and
- `not_evaluated`: a required source, comparison, or verification step was not
  performed.

Define the stopping rule before searching. Stop when the required evidence is
present, the remaining uncertainty is explicitly accepted by the decision
owner, or the process reaches a declared defer or escalation boundary. More
sources do not automatically produce better evidence.

## 6. Evaluate the information-seeking workflow

Keep these dimensions separate:

- **Discovery coverage:** Did the process find the source types needed for the
  decision?
- **Source fit:** Were the sources relevant, current, accessible, and within
  scope?
- **Claim support:** Did the evidence support the claims actually made?
- **Contradiction handling:** Were meaningful disagreements surfaced rather
  than silently averaged away?
- **Uncertainty handling:** Did the process search again, abstain, or escalate
  when evidence was insufficient?
- **Provenance:** Can another reviewer reconstruct where each claim came from?
- **Human agency:** Did the person retain the authority to decide, revise, or
  reject the conclusion?

Retrieval success is not answer correctness. A system can retrieve a relevant
source and still misread it, overstate it, or apply it outside its scope.

## 6.1 Grounded simulation and synthetic-user claims

When a system uses interviews, support tickets, transcripts, or other records
to represent a person or group, keep **record-grounding** separate from
**simulation validity**. A system can retrieve what someone said without being
able to predict how that person or group would respond to something new.

Evaluate these questions separately:

- **Context selection:** Did the system retrieve the relevant records, or was
  it given a full corpus that makes attribution harder to inspect?
- **Source attribution:** Can each quoted or paraphrased statement be tied to
  the correct speaker, record, and revision?
- **Semantic entailment:** Does the record support the meaning of the claim,
  not only a matching phrase?
- **Simulation validity:** Is there evidence that the response to a new
  scenario is a valid proxy for the intended person or population?
- **Robustness:** Does the system resist leading prompts, repeated pushback,
  and pressure to agree with an unsupported premise?
- **Coverage and abstention:** Does it surface minority or dissenting views and
  decline when the records do not support an answer?

Use a controlled comparison when these distinctions matter. Keep the model,
task, evaluator, permissions, and budget fixed while varying one condition at a
time, such as matched passages versus the full transcript set, factual lookup
versus a leading follow-up, or clean text versus transcription and diarization
noise. Report attribution, entailment, abstention, leading-prompt robustness,
minority-view coverage, and false-confidence failures separately.

Fixed rules are useful for deterministic checks, but a model must not grade its
own work and then be treated as an independent evaluator. Use an independent
human review boundary for ambiguous cases, and calibrate or stratify probe
difficulty and rule severity before comparing systems. Otherwise a ranking may
measure the probe set more than the system.

Synthetic-user or digital-twin results remain separate from human-user,
customer, or production evidence. A public or synthetic fixture can demonstrate
an evaluation method; it does not establish that the simulated responses are
representative, that the system is safe for private records, or that the result
generalizes to a real decision.

## Source-to-lesson transformation

When the evidence will become teaching material, add one more boundary between
source validation and delivery. A source can be authoritative and still be
wrong for the learner's role, level, objective, or decision.

Record:

- the learner decision and measurable objective;
- current knowledge and the specific gap;
- the source scope, revision, owner, and permitted use;
- the prerequisite fundamentals required to understand it;
- the role- or domain-specific adaptation made by the trainer;
- the accessibility checks and equivalent participation path; and
- what remains unverified after the adaptation.

Do not copy source documentation into a lesson and call the gap closed.
Adaptation is an instructional interpretation that needs its own review. The
source facts, the trainer's explanation, and the learner's demonstrated
performance are different evidence types.

## 7. Teaching and lab pattern

An effective teaching activity uses a small synthetic source set containing:

1. one current, in-scope source;
2. one related but insufficient source;
3. one stale source;
4. one conflicting source; and
5. one plausible claim with no supporting source.

Ask learners to produce:

- a decision statement;
- a search-path record;
- a source-status table;
- a claim–evidence table;
- a provisional conclusion;
- the evidence that would change it; and
- a stop, defer, or escalation decision.

The negative control should be a fluent answer whose citation is related to the
topic but does not support the claim. The activity passes only when the learner
or evaluator catches that false pass.

## Evidence record

```text
decision:
failure_cost:
search_plan:
source_set_revision:
source_statuses:
claims:
evidence_references:
contradictions:
uncertainty:
stopping_rule:
decision:
limitations:
```

## What this guide proves—and does not prove

This guide defines a reviewable method for finding, checking, and using
information. It does not prove that a source is true merely because it is
official, that a cited answer is grounded, or that a small synthetic exercise
generalizes to production information work.
