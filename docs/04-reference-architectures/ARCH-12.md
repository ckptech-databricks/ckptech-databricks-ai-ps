# ARCH-12 — Enterprise AI and GenAI
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and AI engineering and model risk. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Uncontrolled model lifecycle.

## Requirements and logical architecture
Functional: support Governed data → Training or model selection → MLflow → Serving → Evaluation. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["Governed data"]
  N1["Training or model selection"]
  N2["MLflow"]
  N3["Serving"]
  N4["Evaluation"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Governed registry and approved compute/serving; trace storage and access controls. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["Governed data"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Training or model selection / MLflow / Serving"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Evaluation"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. AI engineering and model risk owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Governed registry and approved compute/serving; trace storage and access controls. Rationale: addresses uncontrolled model lifecycle through explicit component boundaries. Alternative: managed external model endpoint with approved controls. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: drift, leakage, unbounded inference. Test behavior under realistic load and recovery. Scale/cost drivers: tokens, requests, model compute, eval coverage. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: AI engineering and model risk.

## Discovery and positioning
Ask: Who approves model and inference data handling? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: quality, latency and privacy regression test. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
