# ARCH-19 — Regulated enterprise data and AI
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and CISO, privacy and legal. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Regulatory constraints restrict processing.

## Requirements and logical architecture
Functional: support Classified source → Approved ingestion → Restricted zone → Controlled serving → Audit. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Classified source"]
  N1["Approved ingestion"]
  N2["Restricted zone"]
  N3["Controlled serving"]
  N4["Audit"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Region-approved storage/compute/model service; isolated identities; audit archive. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Classified source"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Approved ingestion / Restricted zone / Controlled serving"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Audit"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. CISO, privacy and legal owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Region-approved storage/compute/model service; isolated identities; audit archive. Rationale: addresses regulatory constraints restrict processing through explicit component boundaries. Alternative: keep restricted data on existing approved system. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: cross-border transfer, raw data in logs, unauthorized model use. Test behavior under realistic load and recovery. Scale/cost drivers: encryption, isolation, audit and retention. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: CISO, privacy and legal.

## Discovery and positioning
Ask: Which legal controls are non-negotiable? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: negative access and data-residency evidence review. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [UC official navigation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (verify exact page and applicability before use)
- [NET official navigation](https://docs.databricks.com/aws/en/security/network/) (verify exact page and applicability before use)
