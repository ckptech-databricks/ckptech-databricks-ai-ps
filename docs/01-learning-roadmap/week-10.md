# Week 10 — RFP, demo and PoV (15 hours)
Purpose / audience: Turn features into evidence; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain mandatory vs desirable; compliance; demo narrative; workload benchmark; acceptance. Decide: Design scoped test and bid decision. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-09 AI-10 to draft options/tests; review all assumptions. D: engineers execute controlled tests. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of mandatory vs desirable; compliance; demo narrative; workload benchmark; acceptance | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Draft RFP matrix and demo; inject failed PoV case |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: unsupported preview requirement or weak baseline; objection: Can you commit to our SLA now? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | RFP response and PoV charter |

## Learn where
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-09 AI-10 for an architecture learner. Given requirements, scope and evidence, compare two options for: Design scoped test and bid decision. Explain mechanism and trade-offs, propose a safe test for unsupported preview requirement or weak baseline, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce unsupported preview requirement or weak baseline; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can you commit to our SLA now?” without promising unmeasured results. Interview: What is a fair baseline and failure threshold?

Completion: deliver RFP response and PoV charter; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
