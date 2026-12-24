# ARCH-18 — Multi-domain enterprise data
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and domain and platform owners. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Domains duplicate data and policies.

## Requirements and logical architecture
Functional: support Domain products → Shared contracts → Governed discovery → Cross-domain products. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Domain products"]
  N1["Shared contracts"]
  N2["Governed discovery"]
  N3["Cross-domain products"]
  N0 --> N1 --> N2 --> N3
```
## Physical deployment and trust boundaries
Domain ownership boundaries and shared identity/catalog controls; workload isolation. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Domain products"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Shared contracts / Governed discovery"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Cross-domain products"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. domain and platform owners owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Domain ownership boundaries and shared identity/catalog controls; workload isolation. Rationale: addresses domains duplicate data and policies through explicit component boundaries. Alternative: single centralized domain where scale is low. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: semantic mismatch, unauthorized data sharing. Test behavior under realistic load and recovery. Scale/cost drivers: number of domains, product SLA, shared compute. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: domain and platform owners.

## Discovery and positioning
Ask: Which data product has authoritative ownership? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: contract change and consumer impact test. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [UC official navigation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (verify exact page and applicability before use)
