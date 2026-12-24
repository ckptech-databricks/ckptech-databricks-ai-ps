# ARCH-14 — Legacy platform migration
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and migration lead. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Risky big-bang cutover.

## Requirements and logical architecture
Functional: support Inventory → Wave mapping → Replicate and transform → Reconcile → Cutover or rollback. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Inventory"]
  N1["Wave mapping"]
  N2["Replicate and transform"]
  N3["Reconcile"]
  N4["Cutover or rollback"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Legacy and target coexist; secure replication; isolated test and production environments. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Inventory"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Wave mapping / Replicate and transform / Reconcile"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Cutover or rollback"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. migration lead owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Legacy and target coexist; secure replication; isolated test and production environments. Rationale: addresses risky big-bang cutover through explicit component boundaries. Alternative: retain workloads with weak business case. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: missing dependency or financial mismatch. Test behavior under realistic load and recovery. Scale/cost drivers: dual run, migration labor, egress. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: migration lead.

## Discovery and positioning
Ask: What is the cutover freeze and owner? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: parallel-run reconciliation and rollback drill. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
