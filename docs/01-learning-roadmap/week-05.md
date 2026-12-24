# Week 05 — Unity Catalog and governance (15 hours)
Purpose / audience: Enforce least privilege and accountability; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain metastore/catalog/schema; groups; managed/external; lineage; audit; row/column policies. Decide: Choose governance and ownership boundaries. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-05 to draft options/tests; review all assumptions. D: CISO and IAM specialist approve policies. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of metastore/catalog/schema; groups; managed/external; lineage; audit; row/column policies | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Test synthetic reader vs restricted persona; record audit evidence |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: direct storage access bypass or excessive privilege; objection: Does Unity Catalog make us compliant? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | access control matrix |

## Learn where
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
- [UC official navigation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (verify exact page and applicability before use)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-05 for an architecture learner. Given requirements, scope and evidence, compare two options for: Choose governance and ownership boundaries. Explain mechanism and trade-offs, propose a safe test for direct storage access bypass or excessive privilege, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce direct storage access bypass or excessive privilege; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Does Unity Catalog make us compliant?” without promising unmeasured results. Interview: Where can access bypass catalog enforcement?

Completion: deliver access control matrix; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
