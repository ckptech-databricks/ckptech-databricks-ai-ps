# Capstone — Meridian Grid & Energy (fictional)
Audience: principal SA learner and simulated CIO/CTO/CFO/CISO review board. All numbers below are proposed exercise assumptions, not a real customer or measurements. Objective: modernize grid analytics, ETRM reporting and maintenance knowledge access while preserving operational safety and commercial defensibility.

## Initial brief
- Grid telemetry: assume 100,000 devices reporting every 60 seconds on average (~1,667 events/s before bursts); actual event size and peak profile unknown. No write-back to OT.
- ETRM: authoritative transactional system stays in place; snapshot and CDC for reporting with market-day, timezone, currency and late-adjustment semantics to discover.
- Maintenance: authorized documents; some equipment→feeder→bulletin multi-hop queries. Baseline RAG versus optional GraphRAG, not automatic graph adoption.
- Existing warehouse and Microsoft BI estate; contracts, actual costs, cloud region, data classifications, retention and SLAs not supplied. CISO controls override convenience.

```mermaid
flowchart LR
  OT[OT telemetry] -->|one-way approved gateway| L[Landing and governed lake]
  E[ETRM read-only export or CDC] --> L
  M[Approved maintenance docs] --> L
  L --> P[Curated telemetry and reconciled reporting]
  P --> B[BI and authorized analytics]
  L --> R[ACL-aware baseline RAG]
  R --> G[Optional graph retrieval after evaluation]
  U[Identity, governance and audit] -.-> L
  U -.-> R
```
## Engagement execution (integrated into week 12, 15h)
Session 1: qualify sponsor and requirements, current state and gaps (3h). Session 2: target/alternative architectures, security controls and ADRs (3h). Session 3: migration waves, TCO sensitivity and neutral comparison (3h). Session 4: RFP response, demo story and PoV gates, AI red team (3h). Session 5: executive memo and review board, independent defense and assisted validation assessment (3h).

## Required dossier
Discovery record and stakeholder map; logical/physical architecture with trust boundaries; requirement traceability and security control matrix; 3 ADRs (compute, migration, RAG); migration inventory/waves/rollback; equivalent workload scorecard; three-year cost low/base/high; PoV charter with security/correctness/freshness/quality/cost gates; RFP compliance matrix; demo runbook; executive recommendation and gap register. Use all linked folders. No implementation or benchmark asserted.

## Review board
CIO: why now and who owns value? CTO: why not incumbent? CISO: prove denied access and no OT writes. CFO: validate unit economics and sensitivity. Principal engineer: interpret failure evidence and explain alternative. Procurement: list exclusions and approved obligations. Red team: inject unexpected costs and failed RAG denial test; candidate must stop unsafe deployment and propose remediation. Score with simulation rubric; record unassisted and assisted separately. Completion: all mandatory risks addressed or explicitly blocking, decision conditional/no-go if not validated, owner-approved next step. Reuse by replacing industry assumptions and data flows.
