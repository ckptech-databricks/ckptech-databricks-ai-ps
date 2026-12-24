# ARCH-05 — Batch streaming and CDC
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and data engineering. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Mixed freshness and replay needs.

## Requirements and logical architecture
Functional: support Source → Durable landing → Incremental processing → Curated table → Serving. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Source"]
  N1["Durable landing"]
  N2["Incremental processing"]
  N3["Curated table"]
  N4["Serving"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Approved connectors or broker; checkpoints; isolated pipeline compute; object storage. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Source"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Durable landing / Incremental processing / Curated table"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Serving"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. data engineering owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Approved connectors or broker; checkpoints; isolated pipeline compute; object storage. Rationale: addresses mixed freshness and replay needs through explicit component boundaries. Alternative: scheduled micro-batch instead of continuous processing. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: lost offsets, duplicates, late records. Test behavior under realistic load and recovery. Scale/cost drivers: event rates, state, backlog, connector and compute costs. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: data engineering.

## Discovery and positioning
Ask: What are latency, delete and replay semantics? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: restart replay and reconcile late/duplicate events. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
