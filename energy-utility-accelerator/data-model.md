# Conceptual data model and synthetic contracts

The example is original, simplified and CIM-inspired only at a conceptual entity/relationship level; not a standards implementation. All IDs and values fictional, UTC timestamps where supplied. No actual asset locations, operational configurations or customer identifiers.

| Entity | Grain/key | Critical fields and controls |
|---|---|---|
| asset | asset_id | asset type, feeder reference; source ownership and version needed in production |
| telemetry | raw row; logical event_id | asset, event_utc, arrival_utc, value/unit; exact replay dedup; conflicting IDs quarantined; late policy explicit |
| trade_revision | trade_id + revision | recorded_utc, market_day, interval_utc, MWh, price, currency, status; latest visible version as-of cutoff, cancellation retained |
| condition_sample | asset_id + cutoff_utc | temperature, vibration, feature window, future synthetic label; temporal and asset holdout |
| document | doc_id/version | text, allowed roles, source evidence; deny unknown role |
| graph_node | node_id | type, roles, document ref optional |
| graph_edge | edge_id | from/to, relation, roles, provenance; require both endpoints and edge permitted |
| retrieval_case | case_id | trusted role, query, start node, expected authorized IDs |

Gold telemetry groups by asset and unit; no summing mixed units. ETRM demo is signed quantity × price per currency, not invoice or risk/P&L computation; no FX netting, fees, tariffs, MTM, dispatch or trade execution. Market-day, interval, revisions, DST, rounding, netting and financial source semantics must be approved. Point-in-time features must exclude future labels; labels are designed synthetic, not real failure outcomes. Retrieval demonstrates ID selection and paths only; no LLM answer generation or real authorization. Native data loading uses an isolated sandbox and no production connections. [Synthetic fixture](data/fixture.json) and [demo engine](demo.py).
