# cloud deployment

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C04

**Documented:** AWS examples include S3, Kinesis and DMS; Azure uses ADLS Gen2, Event Hubs and Data Factory; GCP uses Cloud Storage, Pub/Sub and Datastream. [S13](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) [S14](https://docs.databricks.com/gcp/en/lakehouse-architecture/reference) [S15](https://learn.microsoft.com/en-us/azure/databricks/lakehouse-architecture/reference)

**Decision:** Map cloud-native services; do not infer parity.

**Discovery:** Region, contracts, network.

**Evidence required:** Test actual connectors and permissions.

Customer applicability and independent validation: unverified.

## C05

**Documented:** AWS feature availability differs by region; designated services use separate geography rules. [S19](https://docs.databricks.com/aws/en/resources/feature-region-support)

**Decision:** Check feature support and residency separately.

**Discovery:** Region, tier, feature, processing geography.

**Evidence required:** Record applicable table row and residency terms.

Customer applicability and independent validation: unverified.

## C06

**Documented:** Azure architecture guidance covers platform planes and lakehouse concepts. [S22](https://learn.microsoft.com/en-us/azure/databricks/getting-started/architecture)

**Decision:** Use cloud-specific docs for Azure decisions.

**Discovery:** Tenant, subscription, region, identity.

**Evidence required:** Verify exact Azure feature/deployment sections.

Customer applicability and independent validation: unverified.
