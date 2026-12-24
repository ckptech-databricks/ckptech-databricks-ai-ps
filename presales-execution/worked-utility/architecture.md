# S2 — Conceptual HLD and LLD discovery

![Utility conceptual architecture](../../images/utility-presales-conceptual-architecture.svg)

Proposed flow: approved one-way telemetry export and read-only ETRM extracts/CDC to governed landing; curated telemetry and reconciled ETRM reporting to existing BI; authorized documents to ACL-aware retrieval and sourced answers. No path writes to OT or ETRM. Graph retrieval only if measured incremental benefit. Cloud, region, service SKU, deployment details unknown. C04/C10/C11/C14/C16/C17/C20/C21 are scoped KB candidates, not evidence of customer support.

| ADR | Alternatives | Draft choice / reversal condition |
|---|---|---|
| A1 ingestion | Batch export, streaming, federation | Use approved read-only integration; select after latency/source-load tests |
| A2 compute | Serverless, classic, incumbent | No choice until compatibility, residency and cost gates |
| A3 retrieval | Baseline RAG, graph-enhanced retrieval, incumbent search | Baseline first; graph only if quality gain offsets complexity and cost |
| A4 migration | Coexistence, phased replacement | Coexistence until reconciliation, rollback, and owner approval |

LLD outstanding: region and trust boundaries; IAM and catalog ownership; private endpoints and firewall routes; event keys and schema; replay/checkpoints; retention; index refresh and ACL behavior; monitoring and DR. Engineer to deliver verified HLD/LLD before provisioning. CISO reviews K1. No production authorization.
