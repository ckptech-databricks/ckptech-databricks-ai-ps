# Migration decision and wave plan
Audience: migration lead, data owner, SA. Inputs: inventory with dependencies, SLA, source semantics, owners and actual costs. AI-14 proposes waves; specialists validate lineage, conversions and runbooks.

| Wave | Fictional scope | Exit gate | Rollback |
|---|---|---|---|
| 0 | inventory and landing zone | controls and baseline approved | no production change |
| 1 | read-only historical telemetry | count/key reconciliation, freshness | switch consumers back |
| 2 | incremental meter ingestion | replay, latency, negative tests | restore prior pipeline, offsets |
| 3 | ETRM reporting replica | financial totals and market-day semantics signed | retain authoritative ETRM and old reports |
| 4 | optional AI | quality and ACL tests | disable endpoint |

Inventory fields: ID, owner, upstream/downstream, code, data size, freshness, business criticality, dependency, rewrite effort, target, RPO/RTO, rollback, gate. Keep transactional systems authoritative; do not replace them incidentally. Parallel-run and reconcile business keys, nulls, units, amounts and late adjustments; check restore timing and freeze windows. Estimate labor, licenses, dual-run, egress and contingency. Completion: signed workload-level migration/rollback gates, not merely pipeline success. Reuse with a new inventory.
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
