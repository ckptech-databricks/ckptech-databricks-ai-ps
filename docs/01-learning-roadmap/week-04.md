# Week 04 — Spark, Photon and Delta (15 hours)
Purpose / audience: Challenge cost/performance claims; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain driver/executor; stage/task; physical plan; shuffle, skew, spill; AQE; Photon; Delta log; MERGE; clustering. Decide: Choose evidence-backed tuning and layout. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-02 to draft options/tests; review all assumptions. D: performance engineer reproduces and tunes production. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of driver/executor; stage/task; physical plan; shuffle, skew, spill; AQE; Photon; Delta log; MERGE; clustering | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Compare balanced vs skewed join; inspect EXPLAIN and task distributions; compare selective scans |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: hot key; duplicate merge source; incompatible table reader; objection: Can bigger clusters fix this? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | performance diagnosis ADR |

## Learn where
- [Liquid clustering](https://docs.databricks.com/aws/en/tables/clustering) (retrieved 2026-12-24; check scope)
- [SP official navigation](https://spark.apache.org/docs/latest/) (verify exact page and applicability before use)
- [DL official navigation](https://docs.delta.io/) (verify exact page and applicability before use)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-02 for an architecture learner. Given requirements, scope and evidence, compare two options for: Choose evidence-backed tuning and layout. Explain mechanism and trade-offs, propose a safe test for hot key; duplicate merge source; incompatible table reader, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce hot key; duplicate merge source; incompatible table reader; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can bigger clusters fix this?” without promising unmeasured results. Interview: How distinguish skew from broad memory pressure?

Completion: deliver performance diagnosis ADR; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
