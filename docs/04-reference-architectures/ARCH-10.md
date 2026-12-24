# ARCH-10 — DevOps and DataOps
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and platform DevOps. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Unreliable releases.

## Requirements and logical architecture
Functional: support Git → CI tests → Artifact → Approved deployment → Monitoring. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Git"]
  N1["CI tests"]
  N2["Artifact"]
  N3["Approved deployment"]
  N4["Monitoring"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Separate environments, scoped service principals, versioned config and CI runners. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Git"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["CI tests / Artifact / Approved deployment"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Monitoring"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. platform DevOps owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Separate environments, scoped service principals, versioned config and CI runners. Rationale: addresses unreliable releases through explicit component boundaries. Alternative: manual controlled deployment for limited pilot. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: privilege escalation or schema breaking change. Test behavior under realistic load and recovery. Scale/cost drivers: release frequency, runner compute, test environments. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: platform DevOps.

## Discovery and positioning
Ask: Who can approve and revert releases? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: deploy rollback and schema contract test. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/concepts/spark-declarative-pipelines) (retrieved 2026-12-24; check scope)
