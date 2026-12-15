# Design decision: keep terminal-task success separate from claim support

## Problem

A terminal-task benchmark can accept a repository or shell result while the
run still lacks required evidence, contains an unsafe duplicate effect, or
resumes from stale state. Treating the benchmark pass as the full decision
would hide those failure classes.

## Decision

Report terminal-task success and evidence-supported claim support as separate
measurements. Use the terminal-task result to answer whether the task verifier
accepted the declared result. Use ESAC dimensions to answer whether the
completion claim is supported by outcome, recovery safety, evidence
completeness, and the declared claim rule.

## Instead of

Combining the two views into one score, converting an external benchmark pass
into a native ESAC pass, or treating a successful retry as recovery without
checking state, effects, and evidence.

## Why

The distinction preserves the decision boundary that matters to an evaluator:
the visible endpoint and the path that supports it are related but not
interchangeable. It also makes a useful teaching comparison possible without
changing either benchmark's denominator.

## Costs if wrong

The comparison requires an additional evidence report and may produce a more
qualified result than a single benchmark number. A future live adapter also
needs explicit receipt and revision boundaries. Those costs are preferable to
overstating what a task pass proves.

## Decided by

Julie Elkins, 2026-12-15.

## Implementation

- [Terminal-Bench repository](https://github.com/harbor-framework/terminal-bench)
- [Terminal-Bench paper](https://arxiv.org/abs/2601.11868)
- [ESAC-Bench repository](https://github.com/julie-elkins/esac-bench)
- [ESAC-Bench comparison protocol](https://github.com/julie-elkins/esac-bench/blob/main/docs/terminal-bench-esac-comparison.md)
- [Course Lab 9](https://github.com/julie-elkins/claude-evaluation-lab/tree/main/labs/09-terminal-bench-esac-comparison)
- [Interactive browser lab](https://github.com/julie-elkins/claude-evaluation-lab/tree/main/interactive-labs)

## Verification

The synthetic comparison includes terminal-task passes with missing evidence,
duplicate effects after timeout, and stale checkpoints. The report exposes
those divergent cases without producing a composite score.

## What this does not prove

The comparison does not prove Terminal-Bench performance, live model quality,
production recovery, or a universal ranking. A live study would require a new
protocol lock, external benchmark denominator, bounded environment, and
independent review of the evidence path.
