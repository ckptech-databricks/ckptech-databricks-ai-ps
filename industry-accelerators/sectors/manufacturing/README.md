# Manufacturing solution accelerator — MFG

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/04-manufacturing.md).** Goal: Equipment quality and predictive maintenance. Conflict: Plant network intermittent. No actual customer or observed performance. [Architecture SVG](../../../images/industry-manufacturing-architecture.svg).

## Reference architecture (conceptual)
Approved read-only historian/quality export, MES lot context and CMMS labels → approved isolated landing → Bronze: Buffered immutable quality and condition events with source sequence and arrival time → Silver: Replay dedup, conflict quarantine, late-event disposition and point-in-time feature snapshots → Gold: Lot quality analytics and advisory maintenance scores for human review. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Size buffering/replay for intermittent plant networks; compare rules with predictive model, no control writes.

Data contract: quality event (event_id, asset_id, lot_id, event_utc, arrival_utc, value, unit); feature snapshot (asset_id, cutoff_utc, vibration, label_observed_utc); lot master (lot_id, plant, product). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I03, P01, P02, P04 and V3.1 claims C03, C11, C14, C16, C21 before applying.

## Discovery workshop
- How long may plant connectivity be unavailable and what buffers are approved?
- Which lot genealogy and measurement units are authoritative?
- What duplicates, conflicts and late quality records occur?
- Which labels and inspection outcomes are available without future leakage?
- Who owns safety, rollback and false-alarm tolerance?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Plant operations, quality engineer, OT security and maintenance owner. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run MFG --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Replay and reconcile quality event dispositions; time/asset holdout, false alert and miss cost; actual outage/recovery and reverse-path denial. Use labs L04, L05, L08, L09, L10, L15. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Lost/conflicting events silently accepted, control-path access or unsafe maintenance action. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| MFG-R01 Demonstrate replay-safe quality analytics and advisory maintenance without operational control. | Candidate design as above, subject to approved source contracts | Replay and reconcile quality event dispositions; time/asset holdout, false alert and miss cost; actual outage/recovery and reverse-path denial. — UNKNOWN |
| MFG-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| MFG-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| MFG-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Isolated plant pilot, offline buffer/replay drill, parallel lot reporting; keep MES/PLC authoritative; stop new export if source affected. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Reconciled quality events and reviewed maintenance alerts. Hypothesized benefit: Reduced manual quality investigation and avoidable review effort; downtime benefits only with measured attribution. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: cloud-deployment-advisor, delta-optimization-advisor, enterprise-ai-architect. Agents: platform_architect, data_performance, ai_architect. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: CDC replay duplicates quality events after outage. Freeze quality promotion and retest. V3.8 competency references (separate namespace) C04, C08, C11, C19, C21, C29; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
