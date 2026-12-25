# Healthcare solution accelerator — HEALTH

**Fictional extension of [original scenario](../../../docs/19-customer-simulations/06-healthcare.md).** Goal: Operations and document search. Conflict: Patient-identifiable data restricted. No actual customer or observed performance. [Architecture SVG](../../../images/industry-healthcare-architecture.svg).

## Reference architecture (conceptual)
Approved operational encounter export and nonclinical policy/procedure library → approved isolated landing → Bronze: Restricted synthetic encounter history and versioned operational documents → Silver: Purpose-scoped access, encounter dedup and approved aggregation; document ACL and validity mapping → Gold: Operational counts and authorized document search, not clinical recommendations. Candidate Databricks Lakeflow batch/CDC/streaming (verify source support), Delta storage, Unity Catalog governance, SQL/BI and optional advisory AI after validation. Keep source operational systems authoritative; no automatic write-back, decisions or provisioning. Cloud/region/runtime/tier TBD. Compare incumbent improvements and other platforms using equal outcomes. Decision: Minimize identifiable data exposure; choose operational aggregates and authorized nonclinical retrieval.

Data contract: encounter (fictional encounter_id, facility, service_day, status); operational document (id, version, roles, text); retrieval request (trusted role, query, allowed IDs). Preserve source keys, versions, UTC/market or local time semantics, raw history, owner, classifications, data quality disposition and lineage. No actual identifiers, licensed schema or standards conformance. Security owner approves identity, least privilege, residency, audit, storage paths, endpoint permissions and retention. AI only advisory; no irreversible actions. Reopen source register I05, I06, P01, P03, P04 and V3.1 claims C03, C10, C11, C20, C21 before applying.

## Discovery workshop
- What operational outcome and encounter definition is approved?
- Which roles/purposes require identifiable data and what is the legal basis?
- Which jurisdiction, contractual controls, residency and retention apply?
- What FHIR version/profile or export contract does the source actually implement?
- What denial, revocation and audit tests must privacy and security owners witness?
Sponsor, technical owner, CISO, finance and procurement must agree qualification; decision owner: Privacy officer, operational data owner and CISO. Missing facts are unknown, not assumed. Clarify incumbent, cloud, terms, peak shape, data rights and acceptance.

## Demo and proof of value
Run `python3 industry-accelerators/demo.py run HEALTH --out NEW_PRIVATE_FOLDER`. See [fixture](fixture.json) and [native SQL starter](starter.sql). Offline logic only. No native run here. Technical experiment: Operational aggregate parity, forbidden/unknown roles and stale ACL tests, actual index direct-path denial; independent privacy review. Use labs L06, L07, L08, L09, L13, L15. Proposed acceptance: zero unexplained reconciliation difference and zero forbidden success where relevant; all other latency, quality, peak, RPO/RTO, cost and sample-size thresholds owner-approved before tests. Raw output, query/trace IDs, expected results, scope, failures and independent review required. Stop: Unauthorized disclosure, clinical advice from demo or unapproved patient data use. Native SQL is small inline synthetic query only; not full platform implementation. Use existing V3.4 native and AI observation procedures for remaining tests.

## Fictional RFP response (not issued tender)
| Clause | Draft response | Evidence / status |
|---|---|---|
| HEALTH-R01 Provide purpose-scoped operational reporting and nonclinical retrieval with demonstrated denial controls. | Candidate design as above, subject to approved source contracts | Operational aggregate parity, forbidden/unknown roles and stale ACL tests, actual index direct-path denial; independent privacy review. — UNKNOWN |
| HEALTH-R02 Security and residency | Scoped identities, least privilege, authorized read-only export and negative tests | CISO approval, direct paths, audit and local legal review — UNKNOWN |
| HEALTH-R03 Reliability and support | Rehearse recovery and coexistence rollback | Actual scoped RPO/RTO, support terms and recovery logs — UNKNOWN |
| HEALTH-R04 Commercial | Same successful workload and measured rates, no guaranteed savings | Actual metering and contract, finance review — UNKNOWN |

Do not certify compliance or sign bid. Use V3.2 public RFP library for study; no new actual tender obtained. Confirm mandatory clauses and addenda with issuer.

## Migration and delivery
W0 discovery/data rights and baseline; W1 isolated synthetic sandbox and approved trust boundary; W2 Pilot synthetic operations reporting and nonclinical library; validate actual access only in approved environment; keep EHR unchanged. W3 independent control, quality, cost and recovery checks; W4 handoff only with signed acceptance, rollback and support owner. No retirement or production switch without approval. Sequence is proposed, not schedule.

## Executive commercial case
Option A: improve incumbent; B: governed analytics foundation; C: add validated advisory AI only when incremental value justified. Equal-workload unit: Approved operational reports and authorized document requests. Hypothesized benefit: Reduced operational report preparation and policy lookup effort; no clinical outcome claim. Quantify baseline labor, workload, costs and approved benefits privately; include compute, infra, storage, transfer, index/serving, licenses, dual-run, migration and review. Reuse [V3.5 workbook](../../../commercial-intelligence/models/workbench-v3.5-finops.xlsx), [calculator](../../../commercial-intelligence/calculator.py) and [evidence ledger](../../../commercial-intelligence/templates/commercial-evidence.csv). No price, ROI, forecast or vendor ranking claimed. Board ask: discovery and bounded PoV planning only; actual financial approvals absent.

## Specialist and learner handoff
Skills: governance-security-advisor, enterprise-ai-architect, databricks-architecture-advisor. Agents: security_reviewer, ai_architect, platform_architect. Use V3.3 handoff, actual traces required; no invocation implied. V3.6 practice via original facilitator scenario and shared rubric, not new automated persona runs. Challenge inject: Unauthorized retrieval test fails. Suspend search and require independent correction and retest. V3.8 competency references (separate namespace) C05, C12, C22, C23, C24, C29; use original review protocol, no automatic credit. Existing gate policy applies only to separately authorized dossier; do not reuse utility R1–R4 for this industry. [Shared integration](../../integration.md).
