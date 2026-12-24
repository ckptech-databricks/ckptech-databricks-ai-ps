# Week 09 — Discovery and qualification (15 hours)
Purpose / audience: Prevent solving the wrong problem; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain stakeholder map; requirements; business metrics; decision process; value hypotheses. Decide: Qualify or disqualify opportunity. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-08 to draft options/tests; review all assumptions. D: industry SME verifies domain semantics. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of stakeholder map; requirements; business metrics; decision process; value hypotheses | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Run energy discovery role-play with conflicting CFO/CISO needs |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: sponsor has no budget or measurable baseline; objection: Can you just show us a demo? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | discovery readout and qualification record |

## Learn where
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-08 for an architecture learner. Given requirements, scope and evidence, compare two options for: Qualify or disqualify opportunity. Explain mechanism and trade-offs, propose a safe test for sponsor has no budget or measurable baseline, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce sponsor has no budget or measurable baseline; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Can you just show us a demo?” without promising unmeasured results. Interview: Who owns the success metric and decision?

Completion: deliver discovery readout and qualification record; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
