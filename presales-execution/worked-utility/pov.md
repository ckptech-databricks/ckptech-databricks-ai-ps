# S5 — Proposed PoV charter

Hypothesis: governed analytics can satisfy approved freshness and correctness without OT write access; maintenance retrieval can answer authorized queries. Baseline: incumbent or equivalent controlled workload, not supplied. All thresholds are draft exercise values from the [existing charter](../../docs/13-proof-of-value/charter.md), not accepted SLAs.

| Test | Req | Proposed gate | Execution |
|---|---|---|---|
| T1 peak/replay | R1 | p95 freshness ≤5 min; loss rules TBD | NOT RUN |
| T2 reconcile | R2 | zero unexplained difference using agreed semantics | NOT RUN |
| T3 deny | R2/R3 | all forbidden cases denied, including direct path | NOT RUN |
| T4 RAG | R3 | ≥90% expert-accepted grounded answers on 50 held-out cases; report uncertainty | NOT RUN |
| T5 equivalent cost | R4 | customer-approved max cost per successful workload TBD | NOT RUN |
| T6 restart | R1/R2 | RPO/RTO TBD; timed drill | NOT RUN |

Pre-register dataset, environment, versions, peak profile, cold/warm, repeats, exact expected output and acceptance owners. Capture raw logs, failures, usage and checksum; require distinct reviewers. Stop at authorization violation, OT boundary breach or approved budget ceiling. All ceilings and reviewers missing; no spend authorized. GraphRAG variant only after baseline and ACL parity. See evidence-requests.csv.
