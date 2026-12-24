# Week 01 — Platform and enterprise architecture (15 hours)
Purpose / audience: Match workload to platform boundary; principal SA learner. Prerequisite: basic cloud and SQL literacy; otherwise record gaps. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain control/compute planes; object storage; SQL warehouses; classic/serverless; Unity Catalog. Decide: Select execution and ownership model. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-01 to draft options/tests; review all assumptions. D: platform engineer verifies region/compute policy. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of control/compute planes; object storage; SQL warehouses; classic/serverless; Unity Catalog | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Draw two designs for daily ETRM batch plus BI; inspect approved sandbox compute options |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: assume all serverless traffic follows classic network path; objection: Why not our existing warehouse? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | architecture option memo |

## Learn where
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Training home](https://www.databricks.com/learn/training/home) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-01 for an architecture learner. Given requirements, scope and evidence, compare two options for: Select execution and ownership model. Explain mechanism and trade-offs, propose a safe test for assume all serverless traffic follows classic network path, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce assume all serverless traffic follows classic network path; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Why not our existing warehouse?” without promising unmeasured results. Interview: Where does data persist after compute stops?

Completion: deliver architecture option memo; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
