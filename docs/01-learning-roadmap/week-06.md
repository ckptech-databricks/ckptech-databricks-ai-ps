# Week 06 — Compute, FinOps and commercial (15 hours)
Purpose / audience: Make cost claims defensible; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain compute classes; DBUs; VM/infra; storage; network; tags; inference; TCO; ROI. Decide: Select compute and cost guardrails. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-06 to draft options/tests; review all assumptions. D: FinOps verifies invoices and contract rates. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of compute classes; DBUs; VM/infra; storage; network; tags; inference; TCO; ROI | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Calculate three scenarios from synthetic usage inputs; compare idle vs scheduled |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: double count included infrastructure or ignore retries; objection: Can you guarantee 40% savings? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | three-year TCO and sensitivity |

## Learn where
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
- [PRICE official navigation](https://www.databricks.com/product/pricing) (verify exact page and applicability before use)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-06 for an architecture learner. Given requirements, scope and evidence, compare two options for: Select compute and cost guardrails. Explain mechanism and trade-offs, propose a safe test for double count included infrastructure or ignore retries, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce double count included infrastructure or ignore retries; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can you guarantee 40% savings?” without promising unmeasured results. Interview: Which costs are inside the SKU and which are separate?

Completion: deliver three-year TCO and sensitivity; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
