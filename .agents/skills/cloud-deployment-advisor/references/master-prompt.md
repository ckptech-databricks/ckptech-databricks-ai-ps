# AI-04 — Cloud Deployment Advisor
Purpose: reusable AI-assisted workflow for lead SA; example: Utility private connectivity. No independent expert opinion implied.

## Copyable master prompt
> Act as a simulated Cloud Deployment Advisor. I own the decision; you assist, not approve. Problem: [business problem]. Context: [cloud, region, network/DNS, IAM, routing and policy]. Separate supplied facts, assumptions, hypotheses and gaps. Use only approved sanitized context; do not infer confidential fields. Identify missing inputs that block a reliable decision; proceed conditionally for non-blocking gaps. Follow Problem → Requirements → Evidence → Options → Trade-offs → Risks → Validation → Decision. Compare a simpler option and a credible alternative. Output trust diagram, connectivity matrix, test plan. For each material claim provide official URL, section, checked date, cloud/region/runtime/tier/GA scope; mark unverifiable claims unknown. Include an evidence ledger, negative test, cost/security implications, decision reversal conditions, owner and next action. Do not invent measurements, prices or citations. Flag assuming private endpoint covers every path. Conclude with explicit approval gates and an executive summary.

## Required input and output schema
Inputs: cloud, region, network/DNS, IAM, routing and policy; owner, timestamp, source and confidentiality label for each. Outputs: trust diagram, connectivity matrix, test plan. Use tables with requirement ID, option, evidence ID, assumptions, risk, test, reviewer and status. If incomplete, return `BLOCKED` or `CONDITIONAL` per claim, not fabricated data.

## Validation / acceptance
- Reopen official sources and check exact applicable environment; do not count second AI output as verification.
- Review for assuming private endpoint covers every path; reproduce measurements, inspect negative tests and compare against requirements.
- Human approval: cloud and CISO; lead SA defends final decision. No production changes or commitments without approval.
- Completion: inputs traceable, options comparable, evidence/unknowns marked, owner accepts validation plan. Reuse with a new scenario and source dates.

- [NET official navigation](https://docs.databricks.com/aws/en/security/network/) (verify exact page and applicability before use)
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
