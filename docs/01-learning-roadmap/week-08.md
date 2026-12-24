# Week 08 — Enterprise AI and GenAI (15 hours)
Purpose / audience: Deliver useful governed AI; principal SA learner. Prerequisite: prior week evidence and unresolved gap review. Inputs: sanitized scenario, official references, approved sandbox or paper evidence.

## Outcomes and depth
Explain MLflow; model serving; RAG; GraphRAG; agents; eval; retrieval ACL; inference cost. Decide: Choose baseline RAG vs graph vs no AI. A: own trade-offs, discovery and defense. B: understand mechanisms and interpret evidence, not specialist implementation. C: use AI-07 to draft options/tests; review all assumptions. D: AI engineer implements and evaluates; CISO signs. Deprioritize exhaustive syntax, production administration and advanced implementation not affecting this decision.

## Five 3-hour sessions
| Session | Activity | Evidence |
|---|---|---|
| 1 | 1h fundamentals, 1h official docs, 1h closed-book explanation of MLflow; model serving; RAG; GraphRAG; agents; eval; retrieval ACL; inference cost | concept map and source record |
| 2 | 1h requirements, 1h compare designs, 1h sketch | two alternatives and decision criteria |
| 3 | 30m prediction, 45m AI-generated procedure review, 75m experiment, 30m results | lab log: Use synthetic maintenance docs; compare answer/citation and denied queries |
| 4 | 1h failure test, 1h red-team review, 1h customer rehearsal | failure: retrieved forbidden document or prompt injection; objection: Why do we need a graph? |
| 5 | 1h finalize deliverable, 1h unassisted and assisted assessment, 1h remediation | AI evaluation and threat model |

## Learn where
- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
- [Agent capabilities](https://docs.databricks.com/aws/en/agents/concepts) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
- [ML official navigation](https://mlflow.org/docs/latest/) (verify exact page and applicability before use)
- Use the [Academy catalog](https://www.databricks.com/training/catalog) for matching modules only; do not add full courses beyond 15h. Reference design: [official reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference), adapt to selected cloud.

## AI prompt
Act as AI-07 for an architecture learner. Given requirements, scope and evidence, compare two options for: Choose baseline RAG vs graph vs no AI. Explain mechanism and trade-offs, propose a safe test for retrieved forbidden document or prompt injection, cite official sections and mark unknowns. Do not invent results. Ask for critical missing evidence, then provide a conditional plan.

## Validation and customer application
Before executing, predict result and authorize budget/permissions; use synthetic data. Capture actual config, versions, metrics, correctness and cost if available. Compare to prediction; introduce retrieved forbidden document or prompt injection; propose two remediations; rerun or mark not executed. Customer scenario: utility with telemetry, ETRM, analytics and restricted records. Respond to “Why do we need a graph?” without promising unmeasured results. Interview: What evidence justifies agent tool access?

Completion: deliver AI evaluation and threat model; explain core mechanism without AI, justify alternatives, trace critical claims to official documentation and record experiment evidence or explicitly mark blocked. Mentor scores unassisted and assisted separately; failed mandatory control blocks sign-off. Reuse by swapping workload and constraint. Lab execution is not supplied here.
