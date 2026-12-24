# ARCH-15 — Databricks and Snowflake coexistence
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and cross-platform owners. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Different teams need different workload strengths.

## Requirements and logical architecture
Functional: support Lakehouse product → Approved interface → Snowflake consumer → Shared reconciliation. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Lakehouse product"]
  N1["Approved interface"]
  N2["Snowflake consumer"]
  N3["Shared reconciliation"]
  N0 --> N1 --> N2 --> N3
```
## Physical deployment and trust boundaries
Cloud/account boundaries; supported sharing or replication; identity mapped separately. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Lakehouse product"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Approved interface / Snowflake consumer"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Shared reconciliation"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. cross-platform owners owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Cloud/account boundaries; supported sharing or replication; identity mapped separately. Rationale: addresses different teams need different workload strengths through explicit component boundaries. Alternative: one platform if duplication cost exceeds value. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: incompatible write protocol, inconsistent policy. Test behavior under realistic load and recovery. Scale/cost drivers: copy/egress, dual licensing, refresh. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: cross-platform owners.

## Discovery and positioning
Ask: Who is authoritative writer and consumer? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: compare read semantics and revocation across interface. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Snowflake architecture](https://docs.snowflake.com/en/user-guide/intro-key-concepts) (retrieved 2026-12-24; check scope)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
