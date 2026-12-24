# limitations lifecycle

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C24

**Documented:** Runtime, platform and product release notes are published separately. [S20](https://docs.databricks.com/aws/en/release-notes/)

**Decision:** Recheck support and release maturity.

**Discovery:** Runtime, SKU, region, preview terms.

**Evidence required:** Record exact release section and support terms.

Customer applicability and independent validation: unverified.

## C25

**Documented:** AWS serverless limitations and regional support are separately documented. [S04](https://docs.databricks.com/aws/en/compute/serverless/limitations) [S19](https://docs.databricks.com/aws/en/resources/feature-region-support)

**Decision:** Treat unknown availability as blocking.

**Discovery:** Cloud, region, tier, runtime, feature.

**Evidence required:** Applicable documentation and tests.

Customer applicability and independent validation: unverified.
