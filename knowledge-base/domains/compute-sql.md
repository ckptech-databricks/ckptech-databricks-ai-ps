# compute sql

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C07

**Documented:** AWS compute overview distinguishes serverless, classic and SQL warehouses. [S03](https://docs.databricks.com/aws/en/compute/)

**Decision:** Classify workload; compare operational control and economics.

**Discovery:** Concurrency, SLA, libraries, network.

**Evidence required:** Benchmark equal workloads.

Customer applicability and independent validation: unverified.

## C08

**Documented:** AWS serverless notebooks/jobs support Spark Connect rather than RDD APIs; R is unsupported. [S04](https://docs.databricks.com/aws/en/compute/serverless/limitations)

**Decision:** Check code compatibility before serverless migration.

**Discovery:** RDDs, R, UDFs, dependencies, storage.

**Evidence required:** Run compatibility and output parity tests.

Customer applicability and independent validation: unverified.

## C09

**Documented:** SQL warehouses have serverless and classic options. [S03](https://docs.databricks.com/aws/en/compute/)

**Decision:** Evaluate BI-specific compute.

**Discovery:** Query mix, concurrency, startup SLA.

**Evidence required:** Collect p95 and cost at equal workload.

Customer applicability and independent validation: unverified.
