# platform

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C01

**Documented:** Accounts, workspaces and regional metastores organize AWS deployments; control and compute planes have distinct roles. [S01](https://docs.databricks.com/aws/en/getting-started/high-level-architecture)

**Decision:** Choose workspace isolation and governance boundaries.

**Discovery:** Region, identity, ownership, residency.

**Evidence required:** Draw planes and storage boundaries; verify cross-workspace access.

Customer applicability and independent validation: unverified.

## C02

**Documented:** The architecture framework has seven pillars including governance and interoperability. [S02](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected)

**Decision:** Use pillars for ADR review.

**Discovery:** SLOs, privacy, operations.

**Evidence required:** Owner review per pillar.

Customer applicability and independent validation: unverified.

## C03

**Documented:** Medallion is a documented lakehouse pattern. [S21](https://docs.databricks.com/aws/en/getting-started/architecture)

**Decision:** Choose layers based on quality and reuse rather than mandate.

**Discovery:** Replay, retention, consumers.

**Evidence required:** Reconciliation and failure recovery.

Customer applicability and independent validation: unverified.
