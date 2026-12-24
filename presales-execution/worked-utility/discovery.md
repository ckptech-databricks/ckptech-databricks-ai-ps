# S1 — Discovery and workshop

The original scenario assumes 100,000 devices reporting once per minute (~1,667 events/s average); not observed. No actual burst, payload, SLA, market-day rule, cloud or budget supplied.

| Topic | Hypothesis / given scenario | Ask customer owner |
|---|---|---|
| R1 telemetry | Batch/stream read-only gateway | Peak rates, event size, timestamps, lateness, loss, freshness |
| R2 ETRM | Keep transaction system authoritative | Snapshots/CDC, source limits, rounding, adjustments, timezone, currency |
| R3 maintenance AI | Authorized documents and possible multi-hop questions | ACL mapping, source ownership, corpus size, allowed actions, answer quality |
| R4 commercial | Existing warehouse and Microsoft BI | Contracts, workload mix, effective rates, operational effort |
| Cross-cutting | No write to OT | CISO: network paths, identity, residency, DR, audit |

Workshop 90 min: sponsor 10; R1/R2 systems 20; R3/security 20; finance 15; options/risk 15; playback 10. Draft decisions: read-only, test baseline RAG before graph, compare incumbent. All need confirmation. Record unresolved K1 isolation and K2 thresholds/baseline; assign proposed customer roles, not fabricated named owners.
