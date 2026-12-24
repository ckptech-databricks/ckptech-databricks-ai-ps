# ARCH-09 — Compute and FinOps
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and FinOps and platform. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Unattributed or volatile spend.

## Requirements and logical architecture
Functional: support Workload → Compute selection → Usage records → Cost allocation → Budget review. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Workload"]
  N1["Compute selection"]
  N2["Usage records"]
  N3["Cost allocation"]
  N4["Budget review"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Job/SQL/interactive or serverless compute as eligible; billing system tables and cloud bills. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Workload"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Compute selection / Usage records / Cost allocation"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Budget review"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. FinOps and platform owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Job/SQL/interactive or serverless compute as eligible; billing system tables and cloud bills. Rationale: addresses unattributed or volatile spend through explicit component boundaries. Alternative: scheduled classic or fixed capacity where justified. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: idle spend, double-counted infrastructure, untagged usage. Test behavior under realistic load and recovery. Scale/cost drivers: usage by SKU, retry, concurrency and storage/network. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: FinOps and platform.

## Discovery and positioning
Ask: What is the unit of successful business work? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: reconcile attributable cost with invoice and SLA. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
- [PRICE official navigation](https://www.databricks.com/product/pricing) (verify exact page and applicability before use)
