# Telecommunications solution accelerator — TEL

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/07-telecommunications.md).** Goal: Network telemetry and customer analytics. Conflict: High event volume and late records. No actual customer or observed performance. [Architecture SVG](../../../images/industry-telecommunications-architecture.svg).

## Reference architecture (conceptual)
Approved network performance counters and minimized customer/service aggregates → approved isolated landing → Bronze: Immutable counter events with vendor/release, timestamps and arrival metadata → Silver: Replay-safe dedup, late-event disposition, reset and missing-window detection, permitted service dimensions → Gold: Network KPI aggregates and customer/service analytics without network control. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Choose event-time aggregation and late-data policy; weighted ratio rather than average of ratios; compare incumbent discount fairly.

Data contract: counter event (id, cell, window, event_utc, arrival_utc, counter_type, numerator, denominator); service aggregate (region, window, active_services); KPI definition (release, unit, formula). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I07, P01, P02 and V3.1 claims C03, C07, C11, C16, C22 before applying.

## Discovery workshop
- Which release/vendor defines each KPI and counter reset semantics?
- What peak EPS, size, lateness, retention and window completeness apply?
- Which customer/service dimensions may be joined without subscriber exposure?
- What freshness and recovery SLAs are approved?
- What actual incumbent discount, minimum commitments and matched workloads apply?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Network operations, privacy and commercial owner. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run TEL --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Reconcile weighted KPI windows, duplicate and late events, zero denominator and permitted service aggregates; live peak and recovery. Use labs L01, L04, L08, L10, L11, L12. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Invalid denominator, missing windows hidden, forbidden subscriber access or unsupported discount comparison. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| TEL-R01 Provide replay-safe network KPI and customer analytics at equivalent SLA and cost. | Candidate design as above, subject to approved source contracts | Reconcile weighted KPI windows, duplicate and late events, zero denominator and permitted service aggregates; live peak and recovery. — UNKNOWN |
| TEL-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| TEL-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| TEL-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Parallel selected cell/window aggregates and late/replay tests; preserve OSS/BSS as authoritative; rollback consumer pointer. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Correct KPI windows and approved customer analytics at measured peak. Hypothesized benefit: Reduced manual KPI investigation and reporting effort; no churn or revenue claim without measured evidence. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: databricks-architecture-advisor, cloud-deployment-advisor, spark-performance-advisor, finops-tco-advisor. Agents: platform_architect, data_performance, commercial_advisor. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: Incumbent offers steep discount. Recalculate effective rates and equivalent outcome costs; no forced vendor selection. V3.8 competency references (separate namespace) C04, C08, C14, C15, C19, C30; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
