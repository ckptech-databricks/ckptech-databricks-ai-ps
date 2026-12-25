# Banking solution accelerator — BANK

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/01-banking.md).** Goal: Risk reporting and fraud analytics. Conflict: Transaction reconciliation conflicts with restricted PII access. No actual customer or observed performance. [Architecture SVG](../../../images/industry-banking-architecture.svg).

## Reference architecture (conceptual)
Core banking and ledger snapshots, approved transaction CDC, risk reference data and investigator feedback → approved isolated landing → Bronze: Immutable transaction revisions and ledger snapshots, restricted identity crosswalk separate → Silver: As-of transaction state by ID/revision; reconcile by legal entity and currency; quarantine conflicting revisions → Gold: Risk reporting aggregates and human-reviewed fraud triage. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Separate reconciliation evidence from restricted identity access; baseline analyst triage before ML.

Data contract: transaction revision (txn_id, revision, recorded_utc, entity, currency, signed_minor_units, status); ledger control (entity, currency, cutoff, total); alert review (case_id, label_available_at, decision_owner). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I01, P01, P02 and V3.1 claims C03, C10, C14, C16, C21, C22 before applying.

## Discovery workshop
- Which legal entities, reporting cutoffs and risk metrics are authoritative?
- How do reversals, corrections and currency rounding reconcile to ledger?
- Which roles need identity and which only aggregate exposure?
- What are actual fraud review label delays, false-alert costs and escalation rules?
- What stress-period reporting SLA, volume, retention and jurisdiction apply?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Risk controller and CISO; fraud operations owns labels and triage. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run BANK --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Compare as-of ledger controls by entity/currency; replay revisions, deny unauthorized identity, evaluate held-out fraud triage labels separately. Use labs L05, L06, L07, L08, L11, L15. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Unexplained ledger difference, unauthorized identity access, or unsupported fraud decision. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| BANK-R01 Provide reconciled risk reports without exposing restricted identity fields. | Candidate design as above, subject to approved source contracts | Compare as-of ledger controls by entity/currency; replay revisions, deny unauthorized identity, evaluate held-out fraud triage labels separately. — UNKNOWN |
| BANK-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| BANK-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| BANK-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Parallel risk report by legal entity and currency; keep core banking and ledger authoritative; rollback BI pointer if variance unexplained. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Reconciled reporting cycles and analyst-reviewed alerts at equivalent quality. Hypothesized benefit: Reduced reconciliation effort and review backlog; no avoided-loss claim without causal evidence. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: governance-security-advisor, delta-optimization-advisor, enterprise-ai-architect, finops-tco-advisor. Agents: security_reviewer, data_performance, ai_architect, commercial_advisor. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: A vendor claims all regions support a needed feature. Require deployment-specific evidence. V3.8 competency references (separate namespace) C05, C08, C12, C15, C24, C29; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
