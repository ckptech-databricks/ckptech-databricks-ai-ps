# ARCH-11 — High availability and DR
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and SRE and continuity owner. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Business interruption and loss.

## Requirements and logical architecture
Functional: support Primary workload → Durable data and metadata → Recovery copy → Restore workflow. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Primary workload"]
  N1["Durable data and metadata"]
  N2["Recovery copy"]
  N3["Restore workflow"]
  N0 --> N1 --> N2 --> N3
```
## Physical deployment and trust boundaries
Primary and approved recovery region; dependency inventory; replication per service; tested failover. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Primary workload"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Durable data and metadata / Recovery copy"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Restore workflow"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. SRE and continuity owner owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Primary and approved recovery region; dependency inventory; replication per service; tested failover. Rationale: addresses business interruption and loss through explicit component boundaries. Alternative: backup/restore only for tolerant workload. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: unreplicated catalog, checkpoints or identity dependency. Test behavior under realistic load and recovery. Scale/cost drivers: RPO/RTO, replication and standby costs. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: SRE and continuity owner.

## Discovery and positioning
Ask: Which business processes need what RPO/RTO? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: timed restore and reconciliation in isolated target. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
