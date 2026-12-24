# Architect's performance lab guide
Audience: SA and performance specialist; synthetic sandbox only. Inputs: runtime, approved compute budget, sample data and queries. No lab has been executed here.

Spark breaks a job into stages separated by exchanges, tasks process partitions. Shuffle moves data; skew creates uneven tasks; spill can indicate memory pressure but is not sufficient proof. AQE can change runtime plans; Photon is a candidate engine acceleration path, not a guarantee. Delta log coordinates table snapshots and transactional changes; table layout and pruning affect reads, MERGE can rewrite data, and compatibility matters.

## Lab 1 — skew versus size
Predict whether a hot key increases the longest task duration. Ask AI-02 for a reproducible PySpark join with balanced then hot-key synthetic distributions. Hold compute, input count and output semantics fixed; ensure the plan actually shuffles (broadcast may avoid it). Execute EXPLAIN and inspect Spark UI if available; compare max/median task duration, shuffle bytes and spill. Inject a hot key. Compare changing partition/join strategy versus resizing; validate correctness and cost/run. Reject unsupported conclusion if plan changes or output differs.

## Lab 2 — Delta layout and MERGE
Predict scan pruning on selective timestamp/device filter. Ask AI-03 to create two sandbox tables with same rows and supported layouts, plus deterministic updates. Verify runtime/protocol before enabling clustering; compare scans, bytes, elapsed time and maintenance cost. Inject duplicate source keys; deduplicate using explicit business semantics, never arbitrarily. Check counts, keys, version history and reader compatibility. No guarantee of performance improvement.

## Lab 3 — SQL and workload design
Predict concurrency bottleneck; generate SQL aggregating synthetic hourly readings. Compare execution plans and query history on approved compute; inject concurrent demand only within budget. Separate queue time from execution time. Recommend workload isolation or query changes only from evidence.

Log: hypothesis | config | input | plan | run ID | correctness | p95/median | cost | failure | remediation | reviewer. Cleanup only dedicated lab assets. Specialist owns production tuning; architect must defend causal reasoning. Completion: evidence or explicitly blocked and a customer-safe recommendation.
- [SP official navigation](https://spark.apache.org/docs/latest/) (verify exact page and applicability before use)
- [DL official navigation](https://docs.delta.io/) (verify exact page and applicability before use)
- [Liquid clustering](https://docs.databricks.com/aws/en/tables/clustering) (retrieved 2026-12-24; check scope)
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
