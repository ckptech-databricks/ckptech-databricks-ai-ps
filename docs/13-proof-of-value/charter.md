# PoC / PoV charter and benchmark protocol
Audience: sponsor, engineers, SA. PoC asks technical feasibility; PoV asks whether representative business value justifies adoption. Input: signed hypothesis and comparable baseline.

Fictional utility example: telemetry analytics can meet approved freshness and correctness without OT writes, ETRM reporting reconciles, and RAG answers authorized questions. Sample gates below are proposals only, not customer requirements or measured results.

| Metric | Illustrative proposed target | Test |
|---|---|---|
| telemetry freshness | p95 ≤ 5 minutes | timestamp ingestion to curated availability under replay/peak |
| reconciliation | zero unexplained financial difference | compare same snapshot, rounding and currency semantics |
| denied access | 100% forbidden test cases denied | personas and direct access paths |
| RAG | ≥ 90% expert-accepted grounded answers on 50 labeled cases | compare baseline and graph; record confidence intervals/limitations |
| cost | customer-defined max cost per successful workload | meter usage and actual rates |
| recovery | customer-defined RPO/RTO | timed restart/restore |

Run same data, correctness, concurrency, SLA, region, comparable tuning effort and realistic cold/warm conditions. Pre-register versions, config, budget, repeated runs, workload mix, p50/p95 and failure rules. Include retries/idle, storage/network, setup and operations. Report raw runs, variance, failures and limitations; no cherry-picking. Stop on unauthorized access or budget limit. Resource estimate: owner supplies engineer-days and environment budget before run. AI-10 drafts tests; specialists execute; sponsor witnesses and signs pass/fail/conditional. Completion: evidence log, readout, decision and cleanup. Reuse by replacing workload and gates.
