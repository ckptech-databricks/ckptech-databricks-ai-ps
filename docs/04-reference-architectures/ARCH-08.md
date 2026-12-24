# ARCH-08 — Unity Catalog governance
Status: conceptual reference, not deployed or production validated. Audience: SA, customer architect and governance and IAM owners. Inputs: workload inventory, cloud/region, security requirements, SLA, approved commercial constraints. Purpose: Inconsistent permissions and audit.

## Requirements and logical architecture
Functional: support IdP groups → Catalog policy → Governed assets → Consumers → Audit. Non-functional: agree throughput, p95 latency/freshness, correctness, RPO/RTO, privacy and budget with named owners; thresholds TBD, not assumed. Each component receives the preceding interface, enforces its contract and emits traceable outputs. 
```mermaid
flowchart LR
  N0["IdP groups"]
  N1["Catalog policy"]
  N2["Governed assets"]
  N3["Consumers"]
  N4["Audit"]
  N0 --> N1 --> N2 --> N3 --> N4
```
## Physical deployment and trust boundaries
Account and workspace boundaries; metastore mapping; credentials and storage; audit retention. Diagram is conceptual placement; actual account/region/endpoints and identities require cloud review.
```mermaid
flowchart TB
  subgraph Source["Source / customer trust zone"]
    S["IdP groups"]
  end
  subgraph Platform["Approved workload and data zone"]
    P["Catalog policy / Governed assets / Consumers"]
  end
  subgraph Consumer["Consumer or decision zone"]
    C["Audit"]
  end
  S -->|authorized interface| P
  P -->|governed access| C
  I["Identity and audit controls"] -.-> P
```
Treat arrows as interfaces, not necessarily physical network hops. Enforce scoped identity, encryption, access policy and audit at boundaries; validate direct access paths and data residency. governance and IAM owners owns implementation/operations; SA owns recommendation; customer security approves exceptions.

## Options / ADR
Proposed: Account and workspace boundaries; metastore mapping; credentials and storage; audit retention. Rationale: addresses inconsistent permissions and audit through explicit component boundaries. Alternative: separate governance zones when legal isolation requires. Choose alternative if required controls or economics favor it. Record decision, requirement IDs, evidence, reviewer, expiry and reversal trigger in ADR template. Do not infer GA or cross-cloud parity.

## Scale, reliability and economics
Primary risks: direct storage bypass, privilege creep. Test behavior under realistic load and recovery. Scale/cost drivers: groups, audit volume, operational reviews. Estimate actual units × contract rates plus operations, migration and contingency; do not promise savings. Define runbook, alert and escalation owner: governance and IAM owners.

## Discovery and positioning
Ask: Who can access underlying storage independently? Also ask for current baseline, decision maker and non-negotiable controls. Explain value as a testable hypothesis, not a feature promise.

## AI workflow and PoV
Provide sanitized current state, requirements and evidence; use AI-01 and AI-12 to compare two options, identify gaps and produce ADR; specialist reviews. Validate: positive/negative access tests and audit trail. Acceptance: customer signs numerical thresholds before running, all mandatory controls pass, correct outputs match source, and measured cost/latency are within agreed bounds. Otherwise fail or conditionally defer; no results claimed. Reuse by replacing workload and trust-zone constraints.

## Official references
- [UC official navigation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (verify exact page and applicability before use)
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [System tables](https://docs.databricks.com/aws/en/admin/system-tables) (retrieved 2026-12-24; check scope)
