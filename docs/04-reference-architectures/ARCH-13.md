# ARCH-13 — RAG and agentic AI
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and AI and security engineers. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Unreliable answers from enterprise documents.

## Requirements and logical architecture
Functional: support Approved docs → Chunk and index → ACL-filtered retrieval → Model or agent → Cited answer. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Approved docs"]
  N1["Chunk and index"]
  N2["ACL-filtered retrieval"]
  N3["Model or agent"]
  N4["Cited answer"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Governed source tables; supported search service; serving and trace store; optional external graph service. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Approved docs"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Chunk and index / ACL-filtered retrieval / Model or agent"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Cited answer"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. AI and security engineers owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Governed source tables; supported search service; serving and trace store; optional external graph service. Rationale: addresses unreliable answers from enterprise documents through explicit component boundaries. Alternative: keyword/vector baseline, graph only if multi-hop benefit measured. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: prompt injection, stale index, unauthorized document or tool action. Test behavior under realistic load and recovery. Scale/cost drivers: index refresh, token count, p95 latency, graph upkeep. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: AI and security engineers.

## Discovery and positioning
Ask: Which queries truly need graph traversal? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: grounded answer, deny access, injection and abstention tests. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [Agent capabilities](https://docs.databricks.com/aws/en/agents/concepts) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
