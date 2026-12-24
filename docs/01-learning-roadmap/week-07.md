# Week 07 — Modernization and production (15 hours)
Purpose / audience: Reduce cutover risk; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain inventory; dependencies; waves; coexistence; reconciliation; RPO/RTO; CI/CD; DataOps. Decide: Choose migration wave and rollback. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-14 to draft options/tests; review all assumptions. D: migration and SRE own runbooks. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of inventory; dependencies; waves; coexistence; reconciliation; RPO/RTO; CI/CD; DataOps | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Map three workloads; simulate row mismatch and reject cutover |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: missing late-arriving records or untested restore; objection: Can we migrate everything in one quarter? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | wave plan and exit gates |

## Learn where
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-14 for an architecture learner. Given requirements, scope and evidence, compare two options for: Choose migration wave and rollback. Explain mechanism and trade-offs, propose a safe test for missing late-arriving records or untested restore, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce missing late-arriving records or untested restore; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can we migrate everything in one quarter?” without promising unmeasured results. Interview: How do we prove rollback is feasible?

Completion: deliver wave plan and exit gates; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
