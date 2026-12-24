# Spark performance engineer — delegation contract
This is a human engineering responsibility; AI may prepare drafts or execute authorized sandbox tests, never supply human sign-off.

## Work order
- Inputs: event logs, EXPLAIN, stage metrics, cluster/runtime and dataset; requirement IDs, environment, approved budget, owner, data classification and stop conditions.
- Execution: Establish baseline; isolate skew/spill/shuffle hypothesis; change one variable; rerun with same workload and capture billing.
- Deliver: plans, task distributions, repeat runs, rollback plan; raw artifacts with timestamps, environment, run IDs, reproducible commands, known gaps, deviations and rollback.
- Acceptance: Verify improvement in agreed p95 and cost with correctness unchanged. Record actual measured values and test failures, not predicted values.
- Minimum principal architect knowledge: explain the mechanism, compare options, identify failure modes, review the evidence and trade-offs; ask what evidence would invalidate the recommendation.
- Human reviewer role: `performance-engineer`. Name and identity are supplied by the real engagement, not generated. Separate evidence producer from reviewer. Only authorized reviewers attest observed results.
- Stop if authorization, inputs, scope, safety or cost cap is missing; escalate to lead architect. No live changes, secrets or production access implied.

## Handoff record
Requirement IDs / scope / assigned human / approval reference / planned tests / deliverables / evidence IDs / exceptions / disposition / reviewer / date.
