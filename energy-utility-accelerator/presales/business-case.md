# Executive and commercial business cases — illustrative decision memo

**Decision request:** authorize discovery and a separately budgeted synthetic PoV design only, not production, bid or spend. CIO sponsor, CFO/finance, CISO, trading/operations and maintenance owners confirm outcomes. Existing warehouse, BI, OT and ETRM remain in place until real acceptance.

## Option A — governed analytics foundation
Target telemetry visibility and trustworthy trading reports. Measure today’s freshness, reconciliation effort, outages and incident handling; validate alternate architecture including incumbent improvement. Do not monetize avoided outages without approved causal baseline. Use EU01/EU02 and V3.4 L01/L04/L05/L08/L11/L12. Proposed benefits: reduced manual reconciliation, improved visibility; magnitude unknown.

## Option B — foundation plus advisory AI
Add maintenance triage and authorized knowledge retrieval. Compare baseline search/rules to predictive model and RAG. Graph only after incremental value and ACL review. Measure lead time, false alert cost, human search time and independently accepted answers; avoid double counting labor and availability benefits. Add serving, index, embedding, graph, data-labeling, review and monitoring costs. Benefit magnitude unknown.

## Input-driven telemetry envelope
Run `python3 energy-utility-accelerator/commercial/envelope.py`. Exercise assumptions: 100k devices, 60s interval, 500-byte payload, 3× peak, 30-day retention, 0.5 compressed size fraction, two copies and 1.2 overhead. Result is arithmetic: ~1,667 average/s, 5,000 peak/s, 144m events/day, 72 decimal GB/day raw, 2.592 decimal TB modeled retained. Not actual traffic or billed storage. Replace with measured event-size distribution, burst shape, compression, retention, file counts, copies, network and index/backup overhead. No invented DBUs.

## Reuse V3.5 commercial model
[Excel workbook](../../commercial-intelligence/models/workbench-v3.5-finops.xlsx) and [calculator](../../commercial-intelligence/calculator.py) compare incumbent, Databricks, Snowflake, Fabric under equal successful-workload bundles and independent meters. No direct DBU-credit-CU conversion. Use private copy of inputs, actual workload mix, scope-specific effective rates, migration/dual-run and recurring services. Separate technical fit from cost. V3.5 defaults are not utility prices, consumption forecasts or ROI. [Evidence ledger](../../commercial-intelligence/templates/commercial-evidence.csv) mandatory.

CFO business value = approved avoided cost + non-overlapping benefits − incremental run and migration costs, with sensitivity and discounted cash flow in V3.5. Include downside, capacity gaps, scope exclusions and terms. Financial baseline, effective rates, cost ceilings and actual benefit missing. No vendor recommendation from illustration.

## Board summary
Business outcomes first; preserve OT safety and finance correctness. Governed data foundation is candidate, not selected deployment. Test alternatives, fund only approved bounded next step. K1/K2 and T1–T7 gaps remain; no production decision. Deliver conditional options, owners and dates to confirm, and stop rules. CIO/CFO/CISO/engineering/finance/procurement review separately.
