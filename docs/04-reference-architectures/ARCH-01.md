# ARCH-01 — Enterprise Databricks platform
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and platform team. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Fragmented workloads and governance.

## Requirements and logical architecture
Functional: support Sources → Ingestion → Governed lake → SQL and AI → Consumers. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Sources"]
  N1["Ingestion"]
  N2["Governed lake"]
  N3["SQL and AI"]
  N4["Consumers"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Cloud object storage; workspace control and compute boundaries; separate workload compute. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Sources"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Ingestion / Governed lake / SQL and AI"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Consumers"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. platform team owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Cloud object storage; workspace control and compute boundaries; separate workload compute. Rationale: addresses fragmented workloads and governance through explicit component boundaries. Alternative: existing warehouse plus selective lakehouse. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: unsupported serverless connectivity. Test behavior under realistic load and recovery. Scale/cost drivers: concurrency, workload isolation, storage and compute SKU. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: platform team.

## Discovery and positioning
Ask: Which workloads must share data and which require isolation? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: read/write and denied access across workloads. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
