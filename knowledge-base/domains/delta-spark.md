# delta spark

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C13

**Documented:** Liquid clustering is a layout alternative to partitioning and ZORDER; AWS docs identify GA for Delta from DBR 15.4 LTS. [S06](https://docs.databricks.com/aws/en/tables/clustering)

**Decision:** Compare layout choices under changing queries.

**Discovery:** Runtime, protocol, clients, filters.

**Evidence required:** Benchmark scan/write/maintenance with equal results.

Customer applicability and independent validation: unverified.

## C14

**Documented:** Delta MERGE supports insert, update and delete. [S07](https://docs.databricks.com/aws/en/delta/merge)

**Decision:** Specify keys, replay and late updates.

**Discovery:** Uniqueness, ordering, deletes, evolution.

**Evidence required:** Replay duplicates and reconcile target.

Customer applicability and independent validation: unverified.

## C15

**Documented:** AQE can change join strategy, consolidate shuffle partitions and handle skew at runtime. [S08](https://docs.databricks.com/aws/en/optimizations/aqe)

**Decision:** Require diagnostics before resizing.

**Discovery:** Plan, skew, spill, task distribution.

**Evidence required:** Compare executed plans and stage metrics.

Customer applicability and independent validation: unverified.
