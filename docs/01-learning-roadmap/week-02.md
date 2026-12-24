# Week 02 — Cloud, security and deployment (15 hours)
Purpose / audience: Avoid an infeasible landing zone; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain identity federation; private routing; DNS; egress; storage credentials; Azure/AWS/GCP. Decide: Select cloud, network and workspace boundary. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-04 to draft options/tests; review all assumptions. D: cloud/security engineer validates routes and controls. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of identity federation; private routing; DNS; egress; storage credentials; Azure/AWS/GCP | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Trace user and workload paths on a diagram; test allowed/denied access only in sandbox |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: missing private DNS or unauthorized egress; objection: Can all traffic stay private? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | trust-boundary diagram + control matrix |

## Learn where
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [NET official navigation](https://docs.databricks.com/aws/en/security/network/) (verify exact page and applicability before use)
- [AZ official navigation](https://learn.microsoft.com/en-us/azure/databricks/) (verify exact page and applicability before use)
- [AWS official navigation](https://aws.amazon.com/architecture/) (verify exact page and applicability before use)
- [GCP official navigation](https://cloud.google.com/architecture) (verify exact page and applicability before use)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-04 for an architecture learner. Given requirements, scope and evidence, compare two options for: Select cloud, network and workspace boundary. Explain mechanism and trade-offs, propose a safe test for missing private DNS or unauthorized egress, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce missing private DNS or unauthorized egress; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can all traffic stay private?” without promising unmeasured results. Interview: How do user access and compute-to-storage paths differ?

Completion: deliver trust-boundary diagram + control matrix; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
