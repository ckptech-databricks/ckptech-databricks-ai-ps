# Platform architecture decision guide
Purpose: explain the platform to customers. Audience: architecture review board. Input: workload and deployment constraints.

Databricks combines data engineering, SQL analytics and AI on a governed data foundation. Storage persists independently of transient compute; distinguish control plane, compute plane and cloud storage, and verify actual cloud-specific placement. Unity Catalog governs supported assets and operations, not every path to underlying files. Classic and serverless differ in operational ownership, networking and billing. Choose per workload, not as universal defaults.

| Workload | Candidate | Evidence gate |
|---|---|---|
| Scheduled transformations | job compute or eligible serverless | throughput, retry, network, cost/run |
| Interactive BI | SQL warehouse | concurrency, p95, cost/query |
| Streaming | eligible pipeline/stream compute | event lag, state recovery, cost/hour |
| RAG | approved search and serving | quality, authorization, latency, cost/answer |

AI-01 drafts two options, AI-04 tests boundaries; architect validates against official cloud pages. Completion: explain the diagram without AI and choose compute for each workload with evidence. Reuse by workload class. See ARCH-01 and ARCH-09.
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Lakehouse](https://docs.databricks.com/aws/en/lakehouse) (retrieved 2026-12-24; check scope)
