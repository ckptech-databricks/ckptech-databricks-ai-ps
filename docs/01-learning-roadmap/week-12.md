# Week 12 — Capstone (15 hours)
Purpose / audience: Own technical customer outcome; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain all prior mechanisms; evidence ledger; executive recommendation; review board. Decide: Recommend proceed, conditional proceed or no-go. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-12 AI-13 to draft options/tests; review all assumptions. D: review board and customer owners approve. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of all prior mechanisms; evidence ledger; executive recommendation; review board | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Present utility engagement with red team and CFO/CISO review |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: cost overrun or failed negative authorization test; objection: Will you sign off on production today? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | complete decision dossier |

## Learn where
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-12 AI-13 for an architecture learner. Given requirements, scope and evidence, compare two options for: Recommend proceed, conditional proceed or no-go. Explain mechanism and trade-offs, propose a safe test for cost overrun or failed negative authorization test, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce cost overrun or failed negative authorization test; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Will you sign off on production today?” without promising unmeasured results. Interview: Which unresolved risk blocks approval?

Completion: deliver complete decision dossier; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
