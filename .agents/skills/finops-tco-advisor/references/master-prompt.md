# AI-06 — FinOps and TCO Advisor
Purpose: reusable AI-assisted workflow for lead SA; example: ETRM overnight compute. No independent expert opinion implied.

## Copyable master prompt
> Act as a simulated FinOps and TCO Advisor. I own the decision; you assist, not approve. Problem: [business problem]. Context: [SKU usage, contract rates, infra, labor, volumes, SLA]. Separate supplied facts, assumptions, hypotheses and gaps. Use only approved sanitized context; do not infer confidential fields. Identify missing inputs that block a reliable decision; proceed conditionally for non-blocking gaps. Follow Problem → Requirements → Evidence → Options → Trade-offs → Risks → Validation → Decision. Compare a simpler option and a credible alternative. Output three-year low/base/high, unit cost, assumptions. For each material claim provide official URL, section, checked date, cloud/region/runtime/tier/GA scope; mark unverifiable claims unknown. Include an evidence ledger, negative test, cost/security implications, decision reversal conditions, owner and next action. Do not invent measurements, prices or citations. Flag DBU/credit/CU equivalence or included-cost duplication. Conclude with explicit approval gates and an executive summary.

## Required input and output schema
Inputs: SKU usage, contract rates, infra, labor, volumes, SLA; owner, timestamp, source and confidentiality label for each. Outputs: three-year low/base/high, unit cost, assumptions. Use tables with requirement ID, option, evidence ID, assumptions, risk, test, reviewer and status. If incomplete, return `BLOCKED` or `CONDITIONAL` per claim, not fabricated data.

## Validation / acceptance
- Reopen official sources and check exact applicable environment; do not count second AI output as verification.
- Review for DBU/credit/CU equivalence or included-cost duplication; reproduce measurements, inspect negative tests and compare against requirements.
- Human approval: FinOps and commercial owner; lead SA defends final decision. No production changes or commitments without approval.
- Completion: inputs traceable, options comparable, evidence/unknowns marked, owner accepts validation plan. Reuse with a new scenario and source dates.

- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [PRICE official navigation](https://www.databricks.com/product/pricing) (verify exact page and applicability before use)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
- [FABPRICE official navigation](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/) (verify exact page and applicability before use)
