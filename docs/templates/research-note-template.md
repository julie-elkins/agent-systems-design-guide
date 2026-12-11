# Research Note Template

Use one note for each experiment, evaluation comparison, or evidence review.
The goal is to make the reasoning inspectable: another person should be able
to see what was tested, what happened, and what the result does **not** prove.

Keep private prompts, credentials, personal data, proprietary traces, and
unpublished evaluation content out of public notes. Record bounded metadata or
links to an approved private location instead.

## Question

What are we trying to learn, and what decision could this evidence inform?

## Hypothesis

What do we expect to observe, and why?

State the expected direction or comparison when possible. If the hypothesis is
exploratory, say what pattern would still be informative.

## Baseline

What comparison condition gives us a meaningful reference point?

Examples include the current workflow, a simpler method, an unmodified agent,
an outcome-only evaluator, or a no-op or degraded control.

## Method

What data, tasks, tools, versions, procedure, sample size, and stopping rule
will we use?

Record the details needed to repeat the comparison, including:

- the task or case set;
- model, agent, harness, evaluator, and revision identifiers;
- environment and dependency versions;
- attempt budget, timeout, and resource limits;
- outcome and evidence fields being collected; and
- the analysis rule decided before looking at the result, when practical.

## Controls

What checks help reveal false positives, false negatives, evaluator bias, or
environmental effects?

Consider:

- a deliberately degraded or known-bad case;
- a negative control that should be rejected;
- a positive control that should pass;
- a held-out or newly introduced case set;
- a common-agent or common-model comparison;
- a fixed resource budget;
- an independent or human review sample; and
- a check for missing, stale, incomplete, or conflicting evidence.

## Result

What happened?

Report the observed result with the denominator, sample size, uncertainty,
attempt budget, and relevant cost or latency. Keep task success, evaluator
success, evidence completeness, infrastructure status, and abstention separate
when they answer different questions.

## Failure Cases

What failed, behaved unexpectedly, or remained ambiguous?

Classify failures where possible by cause and consequence. For example:
task design, model, agent, tool, harness, environment, evaluator,
infrastructure, data, or human review. Record whether the failure was
recoverable and whether recovery changed the final outcome.

## What This Result Does Not Establish

What claims would be unsupported based on this evidence?

State the boundary plainly. A result from one task set, model, agent,
environment, evaluator, or resource budget may not establish general
capability, production reliability, causal improvement, safety, or
generalization to unseen cases.

## Next Experiment

What is the smallest useful follow-up test?

Name the uncertainty it addresses, the comparison it will change, and the
evidence that would change the next decision. Prefer a focused follow-up over
adding more measurements without a decision attached.

## Review checklist

- [ ] The question is connected to a decision.
- [ ] The baseline is explicit.
- [ ] The method is repeatable from the recorded details.
- [ ] Controls cover the most important false-pass and false-fail risks.
- [ ] Denominators, attempt budgets, and exclusions are visible.
- [ ] Failures are separated from missing evidence and infrastructure errors.
- [ ] The claim boundary is written before the result is reused elsewhere.
- [ ] The next experiment addresses a named uncertainty.
