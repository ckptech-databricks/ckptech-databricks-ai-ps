# Week 11 — Competitive positioning (15 hours)
Purpose / audience: Recommend fit instead of vendor preference; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain Snowflake warehouses; Fabric OneLake/capacity; workload economics; coexistence. Decide: Choose platform or benchmark. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-11 to draft options/tests; review all assumptions. D: platform specialists validate each proposal. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of Snowflake warehouses; Fabric OneLake/capacity; workload economics; coexistence | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Score same workloads across three platforms with unknowns |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: compare DBU to credits or CU directly; objection: Why not Fabric with existing licenses? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | decision scorecard and battlecard |

## Learn where
- [Snowflake architecture](https://docs.snowflake.com/en/user-guide/intro-key-concepts) (retrieved 2026-12-24; check scope)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
- [Fabric overview](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview) (retrieved 2026-12-24; check scope)
- [OneLake](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview?trk=public_post-text) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-11 for an architecture learner. Given requirements, scope and evidence, compare two options for: Choose platform or benchmark. Explain mechanism and trade-offs, propose a safe test for compare DBU to credits or CU directly, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce compare DBU to credits or CU directly; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Why not Fabric with existing licenses?” without promising unmeasured results. Interview: What evidence would make Snowflake preferable?

Completion: deliver decision scorecard and battlecard; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
