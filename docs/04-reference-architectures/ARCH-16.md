# ARCH-16 — Databricks and Fabric coexistence
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and BI and platform teams. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Data engineering plus Microsoft BI ecosystem.

## Requirements and logical architecture
Functional: support Databricks product → Supported link or copy → OneLake or BI model → Reports. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Databricks product"]
  N1["Supported link or copy"]
  N2["OneLake or BI model"]
  N3["Reports"]
  N0 --> N1 --> N2 --> N3
```
## Physical deployment and trust boundaries
Databricks cloud storage and Fabric tenant/capacity; validate shortcut/connector, identity and region. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Databricks product"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Supported link or copy / OneLake or BI model"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Reports"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. BI and platform teams owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Databricks cloud storage and Fabric tenant/capacity; validate shortcut/connector, identity and region. Rationale: addresses data engineering plus microsoft bi ecosystem through explicit component boundaries. Alternative: single Fabric or Databricks platform if sufficient. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: unsupported feature, duplicated semantics, capacity throttle. Test behavior under realistic load and recovery. Scale/cost drivers: capacity, refresh, egress, governance duplication. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: BI and platform teams.

## Discovery and positioning
Ask: Is Direct Lake or another access mode required? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: reconcile report totals and authorization. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Fabric overview](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview) (retrieved 2026-12-24; check scope)
- [OneLake](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview?trk=public_post-text) (retrieved 2026-12-24; check scope)
