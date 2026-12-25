# Retail solution accelerator — RET

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/05-retail.md).** Goal: Demand forecasting and BI. Conflict: Seasonal peak and capacity budget conflict. No actual customer or observed performance. [Architecture SVG](../../../images/industry-retail-architecture.svg).

## Reference architecture (conceptual)
POS orders/returns, stock availability, product/store master, promotion calendar → approved isolated landing → Bronze: Immutable sales/return events and stock snapshots → Silver: Reconciled net units, item/store/day grain, stockout flags, time-valid promotion features → Gold: BI and advisory demand forecast with baseline error by segment. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Compare time-valid seasonal baseline against candidate; size promotion peak using measured concurrency and cost ceiling.

Data contract: sale event (id, store, sku, timestamp, signed_units); daily demand (store, sku, day, units, in_stock); forecast (cutoff, horizon, baseline, candidate, actual). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I04, P01, P02, P04 and V3.1 claims C03, C07, C09, C16, C21, C22 before applying.

## Discovery workshop
- How are returns, cancellations and stockouts represented?
- What forecast horizon and service-level decisions are needed?
- Which promotions were known at prediction time?
- What peak concurrency and promotion-window cost ceiling apply?
- Which store/SKU segments and baseline accuracy matter?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Merchandising, inventory planning and finance. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run RET --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Net units parity and temporal baseline WAPE; exclude explicitly censored periods and report coverage; live concurrency/cost and actual candidate comparison. Use labs L01, L08, L11, L12, L15. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Future leakage, censored demand treated as zero, or peak budget exceeded. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| RET-R01 Demonstrate equivalent BI and time-valid forecast evaluation under agreed peak budget. | Candidate design as above, subject to approved source contracts | Net units parity and temporal baseline WAPE; exclude explicitly censored periods and report coverage; live concurrency/cost and actual candidate comparison. — UNKNOWN |
| RET-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| RET-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| RET-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Parallel store/SKU reporting and forecast shadow mode; keep ordering system authoritative; rollback to approved baseline. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Successful forecast runs and BI queries meeting agreed error/latency under promotion peak. Hypothesized benefit: Reduced manual forecast adjustment and inventory mismatch; no revenue lift or stockout savings without validated counterfactual. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: databricks-architecture-advisor, enterprise-ai-architect, finops-tco-advisor. Agents: platform_architect, ai_architect, commercial_advisor. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: Compute cost spikes during promotion. Reopen sizing and budget; compare actual workload economics. V3.8 competency references (separate namespace) C06, C14, C15, C21, C29, C30; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
