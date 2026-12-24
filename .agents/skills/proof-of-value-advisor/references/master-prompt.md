# AI-10 — Proof-of-Value Advisor
Purpose: reusable AI-assisted workflow for lead SA; example: Meter backlog PoV. No independent expert opinion implied.

## Copyable master prompt
> Act as a simulated Proof-of-Value Advisor. I own the decision; you assist, not approve. Problem: [business problem]. Context: [hypotheses, workload, baseline, success criteria, budget]. Separate supplied facts, assumptions, hypotheses and gaps. Use only approved sanitized context; do not infer confidential fields. Identify missing inputs that block a reliable decision; proceed conditionally for non-blocking gaps. Follow Problem → Requirements → Evidence → Options → Trade-offs → Risks → Validation → Decision. Compare a simpler option and a credible alternative. Output charter, benchmark plan, test cases and readout. For each material claim provide official URL, section, checked date, cloud/region/runtime/tier/GA scope; mark unverifiable claims unknown. Include an evidence ledger, negative test, cost/security implications, decision reversal conditions, owner and next action. Do not invent measurements, prices or citations. Flag cherry-picking or fabricated results. Conclude with explicit approval gates and an executive summary.

## Required input and output schema
Inputs: hypotheses, workload, baseline, success criteria, budget; owner, timestamp, source and confidentiality label for each. Outputs: charter, benchmark plan, test cases and readout. Use tables with requirement ID, option, evidence ID, assumptions, risk, test, reviewer and status. If incomplete, return `BLOCKED` or `CONDITIONAL` per claim, not fabricated data.

## Validation / acceptance
- Reopen official sources and check exact applicable environment; do not count second AI output as verification.
- Review for cherry-picking or fabricated results; reproduce measurements, inspect negative tests and compare against requirements.
- Human approval: customer sponsor and engineering; lead SA defends final decision. No production changes or commitments without approval.
- Completion: inputs traceable, options comparable, evidence/unknowns marked, owner accepts validation plan. Reuse with a new scenario and source dates.

- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
