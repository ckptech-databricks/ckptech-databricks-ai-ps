# Insurance solution accelerator — INS

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/02-insurance.md).** Goal: Claims analytics and document retrieval. Conflict: Claims definitions vary by business line. No actual customer or observed performance. [Architecture SVG](../../../images/industry-insurance-architecture.svg).

## Reference architecture (conceptual)
Read-only claims and policy administration exports; approved policy wording and version history → approved isolated landing → Bronze: Immutable claim status history and versioned policy documents with effective intervals → Silver: Business-line-specific status dictionary, claims as-of state, document version and role mapping → Gold: Line-specific claims counts and authorized policy retrieval for adjuster review. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Keep distinct claim semantics; retrieve policy wording effective at relevant date, not merely latest.

Data contract: claim revision (claim_id, line, revision, status, effective_time); status dictionary (line, status, canonical_status, version); policy document (policy_id, version, effective_from/to, roles, text). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I02, P01, P03, P04 and V3.1 claims C03, C10, C14, C20, C21 before applying.

## Discovery workshop
- Who owns each business-line status mapping and reopened-claim rules?
- Which policy version applies to loss date and jurisdiction?
- Which claims fields or policy documents are restricted?
- What evidence is required for an adjuster to accept a citation?
- Which consumer-impacting AI uses are prohibited or subject to review?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Claims owner, compliance and policy-content owner. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run INS --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Reconcile each line using approved dictionary; test unknown status, expired versions, unknown role and citation/abstention. Use labs L05, L07, L08, L13, L15. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Outdated policy cited, line definition mismatch, or forbidden retrieval. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| INS-R01 Reconcile line-specific claim metrics and retrieve only applicable authorized policy versions. | Candidate design as above, subject to approved source contracts | Reconcile each line using approved dictionary; test unknown status, expired versions, unknown role and citation/abstention. — UNKNOWN |
| INS-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| INS-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| INS-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Pilot one line; compare claims counts and loss-date policy lookups; retain incumbent claims adjudication and rollback search. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Reconciled claims reporting and authorized policy lookup per reviewed case. Hypothesized benefit: Less manual status reconciliation and document search; no automatic claim decision or payout saving. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: databricks-architecture-advisor, governance-security-advisor, enterprise-ai-architect. Agents: platform_architect, security_reviewer, ai_architect. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: A model cites outdated policy wording. Block use and require effective-date and citation tests. V3.8 competency references (separate namespace) C06, C12, C22, C23, C24, C29; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
