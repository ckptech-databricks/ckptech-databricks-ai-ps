# Utility proof of value — proposed only

Reuse V3.2 T1–T6 and V3.4 lab procedures. No tests below run in an actual workspace. All targets draft or TBD; pre-register owner-approved thresholds, representative sample, identity, baseline, dataset version, cold/warm and concurrency, actual budget and stop conditions. No provisioning authorized.

| Test | Use cases / existing req | Draft acceptance and evidence | Owner |
|---|---|---|---|
| T1 telemetry peak/replay | EU01/R1 | p95 freshness ≤5 min exercise target, event loss/peak TBD; source counts, per-event arrivals, latency distribution, quarantine and replay; L04/L08 | operations |
| T2 ETRM reconcile | EU02/R2 | zero unexplained difference, approved as-of semantics; source/target snapshots, currency totals, tombstones; L05 | finance |
| T3 denial | EU01/EU04/EU05/R2,R3 | zero forbidden success, all expected denies confirmed, no OT writes; role/direct-path and revoked ACL evidence; L06/L07/L09/L13/L14 | CISO |
| T4 RAG | EU04/R3 | ≥90% expert-accepted grounded answers on ≥50 held-out cases draft floor, abstention and latency TBD; raw answer/citation traces; L13/L15 | AI + content owner |
| T4b optional graph | EU05/R3 | paired incremental quality threshold/cost/latency TBD, no leakage in either; same questions/data/ACL, path provenance; L14 | AI/FinOps |
| T5 cost | EU01–05/R4 | approved cost per successful equivalent bundle TBD; reconciled usage/rates and infrastructure; L01/L11/L12 | CFO |
| T6 restart | EU01/EU02/R1,R2 | RPO/RTO and scope TBD; separate restart and restore/failover, raw logs; L04/L10 | SRE |
| T7 proposed maintenance extension | EU03, scope to be approved | time/asset held-out lead time, false alarm/miss cost, label availability, baseline comparison, drift and human approval; thresholds TBD | maintenance/ML |

T7 is not a new binding R1–R4 gate. Add a separate approved requirement to a private dossier only after discovery and policy review; do not silently relabel predictive maintenance as approved. Lab mappings are candidate evidence, not approvals. All 21 original evidence records remain missing. Stop on unauthorized access, source impact, safety issue, approved cost ceiling, invalid labels/metrics or changed scope. Preserve failures and dissent; independent reviewers and human approval required. Use V3.3 handoff and V3.4 evidence contract. No test scores fabricated.
