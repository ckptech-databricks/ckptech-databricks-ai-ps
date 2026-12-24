# Three-year TCO workbook alternative — editable CSV + Python model
Purpose: compare equivalent outcomes, not vendor units. Audience: FinOps, CFO, SA. Inputs: customer quotes, workload volumes, measured usage, currency and rates; all sample values fictional. Model uses annual currency units and assumes operating cost repeats with annual growth; migration/dual run at year 1. No present value or tax unless added; no vendor rate claim.

Databricks: SKU-specific billed units × effective rate plus separately billed infrastructure if applicable. Snowflake: workload credits × effective rate, plus serverless/services/storage where applicable. Fabric: capacity time × effective rate plus other applicable costs; assess utilization and throttling. Never equate DBU, credits and CU. For all, include storage, egress, licensing, operations, support, AI inference, migration and dual-run. Check whether infrastructure is included to avoid double counting. Compare annual successful workloads at equal quality and SLA. ROI = (verified benefits − incremental costs)/incremental costs, when incremental costs >0; don't claim ROI without baseline.

Run `python 07-finops-tco/tco.py 07-finops-tco/illustrative-input.csv` from root. Replace synthetic rows with evidence-backed annual amounts. Use low/base/high to challenge utilization, growth and price assumptions. Reconcile actual bills and sign off with FinOps. Completion: auditable inputs, comparable scope, sensitivity and approval. No price or performance findings claimed.
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
- [PRICE official navigation](https://www.databricks.com/product/pricing) (verify exact page and applicability before use)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
- [SFPRICE official navigation](https://www.snowflake.com/en/pricing/) (verify exact page and applicability before use)
- [FABPRICE official navigation](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/) (verify exact page and applicability before use)
