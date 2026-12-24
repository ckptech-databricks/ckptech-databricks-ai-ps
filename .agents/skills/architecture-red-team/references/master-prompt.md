# AI-12 — Architecture Red Team
Purpose: reusable AI-assisted workflow for lead SA; example: Reject unapproved cross-region AI. No independent expert opinion implied.

## Copyable master prompt
> Act as a simulated Architecture Red Team. I own the decision; you assist, not approve. Problem: [business problem]. Context: [ADR, assumptions, controls, alternatives, evidence]. Separate supplied facts, assumptions, hypotheses and gaps. Use only approved sanitized context; do not infer confidential fields. Identify missing inputs that block a reliable decision; proceed conditionally for non-blocking gaps. Follow Problem → Requirements → Evidence → Options → Trade-offs → Risks → Validation → Decision. Compare a simpler option and a credible alternative. Output failure modes, blockers, falsifiers, severity and owners. For each material claim provide official URL, section, checked date, cloud/region/runtime/tier/GA scope; mark unverifiable claims unknown. Include an evidence ledger, negative test, cost/security implications, decision reversal conditions, owner and next action. Do not invent measurements, prices or citations. Flag treating AI agreement as independent verification. Conclude with explicit approval gates and an executive summary.

## Required input and output schema
Inputs: ADR, assumptions, controls, alternatives, evidence; owner, timestamp, source and confidentiality label for each. Outputs: failure modes, blockers, falsifiers, severity and owners. Use tables with requirement ID, option, evidence ID, assumptions, risk, test, reviewer and status. If incomplete, return `BLOCKED` or `CONDITIONAL` per claim, not fabricated data.

## Validation / acceptance
- Reopen official sources and check exact applicable environment; do not count second AI output as verification.
- Review for treating AI agreement as independent verification; reproduce measurements, inspect negative tests and compare against requirements.
- Human approval: review board; lead SA defends final decision. No production changes or commitments without approval.
- Completion: inputs traceable, options comparable, evidence/unknowns marked, owner accepts validation plan. Reuse with a new scenario and source dates.

- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
