# Week 03 — Lakehouse and enterprise data (15 hours)
Purpose / audience: Deliver reusable trustworthy data; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain medallion; domain products; modeling grain; batch, streaming, CDC; replay. Decide: Select ingestion mode and product ownership. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-01 to draft options/tests; review all assumptions. D: data engineer implements production connectors. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of medallion; domain products; modeling grain; batch, streaming, CDC; replay | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Use synthetic meter readings with duplicate and late events; compare expected vs actual gold counts |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: duplicate CDC event or schema change; objection: Why not query raw files directly? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | data product contract + flow |

## Learn where
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Lakehouse](https://docs.databricks.com/aws/en/lakehouse) (retrieved 2026-12-24; check scope)
- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-01 for an architecture learner. Given requirements, scope and evidence, compare two options for: Select ingestion mode and product ownership. Explain mechanism and trade-offs, propose a safe test for duplicate CDC event or schema change, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce duplicate CDC event or schema change; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Why not query raw files directly?” without promising unmeasured results. Interview: What makes a CDC replay safe?

Completion: deliver data product contract + flow; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
