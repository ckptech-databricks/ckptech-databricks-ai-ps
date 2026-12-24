# ingestion migration

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C16

**Documented:** Lakeflow pipelines use Spark Declarative Pipelines and add CDC, expectations and event logging. [S09](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines)

**Decision:** Compare declarative and existing orchestration.

**Discovery:** CDC semantics, checkpoints, schema drift.

**Evidence required:** Test restart, replay and late events.

Customer applicability and independent validation: unverified.

## C17

**Documented:** AWS and GCP reference guides distinguish ingestion from federation and query pushdown. [S13](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) [S14](https://docs.databricks.com/gcp/en/lakehouse-architecture/reference)

**Decision:** Consider coexistence before copying data.

**Discovery:** Source load, network, access, egress.

**Evidence required:** Measure source impact and parity.

Customer applicability and independent validation: unverified.

## C18

**Documented:** Reference architectures span sources through consumption; they do not establish a cutover SLA. [S13](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) [S14](https://docs.databricks.com/gcp/en/lakehouse-architecture/reference) [S15](https://learn.microsoft.com/en-us/azure/databricks/lakehouse-architecture/reference)

**Decision:** Plan pilot, dual run, rollback.

**Discovery:** Dependencies, downtime, reconciliation.

**Evidence required:** Acceptance and rollback rehearsal.

Customer applicability and independent validation: unverified.
