# ARCH-03 — Enterprise lakehouse
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and data product owners. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Inconsistent metrics and duplicated pipelines.

## Requirements and logical architecture
Functional: support Sources → Bronze → Silver → Gold → BI and AI. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Sources"]
  N1["Bronze"]
  N2["Silver"]
  N3["Gold"]
  N4["BI and AI"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Object storage, governed Delta tables and separate job/SQL compute. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Sources"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Bronze / Silver / Gold"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["BI and AI"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. data product owners owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Object storage, governed Delta tables and separate job/SQL compute. Rationale: addresses inconsistent metrics and duplicated pipelines through explicit component boundaries. Alternative: warehouse-first or fewer layers for simple workload. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: duplicate late data and schema drift. Test behavior under realistic load and recovery. Scale/cost drivers: incremental processing, table growth, storage retention. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: data product owners.

## Discovery and positioning
Ask: Which grain and freshness are required? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: reconcile source and gold by business key. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Lakehouse](https://docs.databricks.com/aws/en/lakehouse) (retrieved 2026-12-24; check scope)
- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines) (retrieved 2026-12-24; check scope)
