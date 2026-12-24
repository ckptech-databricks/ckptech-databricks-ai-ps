# Compute decision guide

[S03 compute](https://docs.databricks.com/aws/en/compute/) and [S04 limitations](https://docs.databricks.com/aws/en/compute/serverless/limitations) are AWS baseline only.

1. Classify BI SQL, scheduled engineering, interactive, streaming, ML or serving. Identify SLA, concurrency and data size.
2. For BI compare SQL warehouse options; for notebooks/jobs compare serverless and classic where supported. Specialized ML/serving needs a separate review.
3. Check APIs, language, dependencies, identity, storage, network, region, runtime and residency. Required unsupported feature rules out candidate unless approved redesign. Unknown blocks commitment.
4. Benchmark identical inputs, correctness, load and SLA. Capture startup, p95, errors, metered and cloud cost, operator effort.
5. Record ADR with alternatives, scope, tradeoffs and owner-approved next step. No numeric sizing or commercial promise.
