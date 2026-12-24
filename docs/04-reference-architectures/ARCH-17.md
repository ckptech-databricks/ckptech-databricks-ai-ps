# ARCH-17 — Enterprise platform observability
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and SRE and FinOps. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: No end-to-end operational evidence.

## Requirements and logical architecture
Functional: support Jobs and queries → Metrics and audit → Correlation → Alert → Runbook. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Jobs and queries"]
  N1["Metrics and audit"]
  N2["Correlation"]
  N3["Alert"]
  N4["Runbook"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
System tables where available; external logs and monitoring; restricted telemetry store. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Jobs and queries"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Metrics and audit / Correlation / Alert"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Runbook"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. SRE and FinOps owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: System tables where available; external logs and monitoring; restricted telemetry store. Rationale: addresses no end-to-end operational evidence through explicit component boundaries. Alternative: central external observability with approved export. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: blind spot or sensitive trace exposure. Test behavior under realistic load and recovery. Scale/cost drivers: log volume, retention, alert fatigue. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: SRE and FinOps.

## Discovery and positioning
Ask: Which SLIs and cost allocations are mandatory? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: inject failed job; trace alert to owner. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
