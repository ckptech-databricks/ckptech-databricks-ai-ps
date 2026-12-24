# SRE/DevOps engineer — delegation contract
This is a human engineering responsibility; AI may prepare drafts or execute authorized sandbox tests, never supply human sign-off.

## Work order
- Inputs: SLO/RPO/RTO, deployment controls, monitoring; requirement IDs, environment, approved budget, owner, data classification and stop conditions.
- Execution: Design CI/CD and observability; rehearse failure, restore and alert routing in approved sandbox.
- Deliver: runbook, restore times, alerts and rollback log; raw artifacts with timestamps, environment, run IDs, reproducible commands, known gaps, deviations and rollback.
- Acceptance: Check recovery targets and owner handover. Record actual measured values and test failures, not predicted values.
- Minimum principal architect knowledge: explain the mechanism, compare options, identify failure modes, review the evidence and trade-offs; ask what evidence would invalidate the recommendation.
- Human reviewer role: `sre-reviewer`. Name and identity are supplied by the real engagement, not generated. Separate evidence producer from reviewer. Only authorized reviewers attest observed results.
- Stop if authorization, inputs, scope, safety or cost cap is missing; escalate to lead architect. No live changes, secrets or production access implied.

## Handoff record
Requirement IDs / scope / assigned human / approval reference / planned tests / deliverables / evidence IDs / exceptions / disposition / reviewer / date.
