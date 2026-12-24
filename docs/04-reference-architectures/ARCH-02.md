# ARCH-02 — Secure cloud and private networking
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and cloud and security team. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Restricted traffic and identity.

## Requirements and logical architecture
Functional: support User IdP → Private workspace access → Compute → Approved storage. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["User IdP"]
  N1["Private workspace access"]
  N2["Compute"]
  N3["Approved storage"]
  N0 --> N1 --> N2 --> N3
```
## Physical deployment and trust boundaries
Customer VPC/VNet for eligible classic deployment; serverless network path independently verified; private DNS and egress controls. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["User IdP"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Private workspace access / Compute"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Approved storage"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. cloud and security team owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Customer VPC/VNet for eligible classic deployment; serverless network path independently verified; private DNS and egress controls. Rationale: addresses restricted traffic and identity through explicit component boundaries. Alternative: public endpoint with approved compensating controls. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: DNS failure or unintended public path. Test behavior under realistic load and recovery. Scale/cost drivers: subnet IPs, endpoints, NAT/egress. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: cloud and security team.

## Discovery and positioning
Ask: What traffic must be private, including service-to-service? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: verify route and DNS; deny unapproved egress. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [NET official navigation](https://docs.databricks.com/aws/en/security/network/) (verify exact page and applicability before use)
