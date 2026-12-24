# AI-07 — Enterprise AI Architect
Purpose: reusable AI-assisted workflow for lead SA; example: Maintenance GraphRAG. No independent expert opinion implied.

## Copyable master prompt
> Act as a simulated Enterprise AI Architect. I own the decision; you assist, not approve. Problem: [business problem]. Context: [queries, corpus, ACL, models, tool permissions, quality/latency budget]. Separate supplied facts, assumptions, hypotheses and gaps. Use only approved sanitized context; do not infer confidential fields. Identify missing inputs that block a reliable decision; proceed conditionally for non-blocking gaps. Follow Problem → Requirements → Evidence → Options → Trade-offs → Risks → Validation → Decision. Compare a simpler option and a credible alternative. Output baseline vs graph/agent options, evaluation, threat model. For each material claim provide official URL, section, checked date, cloud/region/runtime/tier/GA scope; mark unverifiable claims unknown. Include an evidence ledger, negative test, cost/security implications, decision reversal conditions, owner and next action. Do not invent measurements, prices or citations. Flag unsupported endpoint/ACL guarantee. Conclude with explicit approval gates and an executive summary.

## Required input and output schema
Inputs: queries, corpus, ACL, models, tool permissions, quality/latency budget; owner, timestamp, source and confidentiality label for each. Outputs: baseline vs graph/agent options, evaluation, threat model. Use tables with requirement ID, option, evidence ID, assumptions, risk, test, reviewer and status. If incomplete, return `BLOCKED` or `CONDITIONAL` per claim, not fabricated data.

## Validation / acceptance
- Reopen official sources and check exact applicable environment; do not count second AI output as verification.
- Review for unsupported endpoint/ACL guarantee; reproduce measurements, inspect negative tests and compare against requirements.
- Human approval: AI engineer and CISO; lead SA defends final decision. No production changes or commitments without approval.
- Completion: inputs traceable, options comparable, evidence/unknowns marked, owner accepts validation plan. Reuse with a new scenario and source dates.

- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
- [Agent capabilities](https://docs.databricks.com/aws/en/agents/concepts) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
