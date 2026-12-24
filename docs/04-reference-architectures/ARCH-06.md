# ARCH-06 — Spark execution and performance
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and performance engineer. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Slow or expensive distributed jobs.

## Requirements and logical architecture
Functional: support Driver plan → Stage scheduling → Executor tasks → Shuffle and spill → Result. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Driver plan"]
  N1["Stage scheduling"]
  N2["Executor tasks"]
  N3["Shuffle and spill"]
  N4["Result"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Approved Spark compute; worker memory/disk and network; event evidence where available. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Driver plan"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Stage scheduling / Executor tasks / Shuffle and spill"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Result"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. performance engineer owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Approved Spark compute; worker memory/disk and network; event evidence where available. Rationale: addresses slow or expensive distributed jobs through explicit component boundaries. Alternative: SQL/Photon path or change join/layout rather than resize. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: one hot partition, spill, excessive scan. Test behavior under realistic load and recovery. Scale/cost drivers: task tail, shuffle bytes, scanned data, cost per run. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: performance engineer.

## Discovery and positioning
Ask: Is the tail isolated to a few tasks or all tasks? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: same input compare baseline and one change. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [SP official navigation](https://spark.apache.org/docs/latest/) (verify exact page and applicability before use)
- [Databricks architecture](https://docs.databricks.com/aws/en/getting-started/architecture) (retrieved 2026-12-24; check scope)
