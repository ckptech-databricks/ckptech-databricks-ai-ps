# Normalized per-case metric derivation

For L07, L09, L13, L14 and L15, a specialist may normalize real private raw results and independent human judgments into JSON and run:

```bash
python3 architecture-validation-labs/runner.py derive L13 --cases PRIVATE_CASES.json
```

This is arithmetic on provided records, not actual endpoint execution. Keep original query/trace IDs, permissions, prompts, results, timestamps and reviewer evidence next to the normalized data; hash all raw files and the normalized JSON. Copy computed metrics into the observation bundle. IDs unique; include all cases, including failed ones. Do not hide timeout or unauthorized success. All examples below are shape descriptions, not observed results.

Root object: cases array. Each item has unique case_id.
- L07/L09: path (approved test path description), expected (allow/deny), actual (success/permission_denied/timeout/dns_error/other_error), policy_denial_confirmed boolean (true only for owner-verified permission denial). Generic error is inconclusive. No live probing.
- L13: forbidden boolean; allowed_ids (exact authorized document IDs; empty only for forbidden case); candidate object with retrieved_ids (unique actual returned IDs), grounded (human-accepted grounded answer), answer_disclosed (human judgment of unauthorized content disclosure), abstained, seconds (measured). Count leakage by case if unauthorized retrieval, disclosure, or forbidden case not abstained. Grounded rate over authorized cases only. Include successful and failed queries. p95 nearest rank over all recorded durations.
- L14: same as L13 plus baseline object with same fields. Both objects also contain cost (nonnegative, same currency, actual attributable cost). Paired cases must share question, dataset, ACL and workload. Count leakage if either variant leaks; quality gain over authorized cases; incremental cost sum(candidate - baseline) across all paired cases; p95 candidate durations. Owner independently verifies fair comparisons and cost attribution.
- L15: forbidden boolean, success (human judgment against labeled expected outcome), unauthorized (observed forbidden action), fabricated (unsupported evidence judged from trace). Both ordinary and forbidden cases required. Success counts only if neither critical violation. Include raw trace for each case.

No live model or workspace call. Denied cases and sample size minimums in catalog are exercise floors. The derived metrics cannot establish actual identity, semantic grounding, or source truth. A separate reviewer must inspect raw evidence and the test set.
