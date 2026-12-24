# finops commercial

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C22

**Documented:** AWS system.billing.usage provides account usage records with documented access and delivery timing. [S10](https://docs.databricks.com/aws/en/admin/system-tables/billing)

**Decision:** Combine usage with commercial and cloud charges.

**Discovery:** SKU, unit, attribution, corrections, contract.

**Evidence required:** Reconcile invoice and workload outputs.

Customer applicability and independent validation: unverified.

## C23

**Documented:** Databricks publishes pay-as-you-go and committed-use pricing approaches. [S11](https://www.databricks.com/product/pricing)

**Decision:** Request scoped quote; list price is not effective price.

**Discovery:** Cloud, region, SKU, storage, network, currency.

**Evidence required:** Equal-workload comparisons with signed inputs.

Customer applicability and independent validation: unverified.
