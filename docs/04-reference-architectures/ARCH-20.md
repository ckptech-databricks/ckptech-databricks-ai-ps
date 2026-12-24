# ARCH-20 — End-to-end customer pre-sales
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and lead SA plus customer owners. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Need an approved modernization decision.

## Requirements and logical architecture
Functional: support Grid and ETRM → Lakehouse products → BI and optional RAG → Evidence → Approval. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Grid and ETRM"]
  N1["Lakehouse products"]
  N2["BI and optional RAG"]
  N3["Evidence"]
  N4["Approval"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Illustrative cloud-neutral landing zone; isolated PoV sandbox; production scope only after gates. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Grid and ETRM"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Lakehouse products / BI and optional RAG / Evidence"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Approval"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. lead SA plus customer owners owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Illustrative cloud-neutral landing zone; isolated PoV sandbox; production scope only after gates. Rationale: addresses need an approved modernization decision through explicit component boundaries. Alternative: phased coexistence or no-go. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: unsafe OT access, reconciliation mismatch, unvalidated TCO. Test behavior under realistic load and recovery. Scale/cost drivers: telemetry growth, data SLAs, AI cost and migration dual-run. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: lead SA plus customer owners.

## Discovery and positioning
Ask: Who approves architecture and funding? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: witnessed PoV against agreed correctness, security and cost. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [Billable usage](https://docs.databricks.com/aws/en/admin/system-tables/billing) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
