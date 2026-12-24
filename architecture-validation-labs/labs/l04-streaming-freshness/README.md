# L04 — Streaming freshness and replay

**Architecture decision:** Evaluate microbatch freshness and duplicate/replay semantics.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C16, C14; V3.2 requirements R1, stages S4, S5; candidate gate topics correctness, reliability. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L04 --out "$HOME/workbench-labs/L04-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills proof-of-value-advisor, delta-optimization-advisor and subagent candidates data_performance. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Run bounded AvailableNow batches over synthetic files in a new UC volume path, repeat same checkpoint then add a file. Track source IDs, event/arrival timestamps and target visibility; inject duplicates and late events in separate authorized test.

Starter: [native/streaming.py](../../native/streaming.py) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| unexpected_ids | eq | 0 (exercise minimum) |
| duplicate_ids | eq | 0 (exercise minimum) |
| observations | ge | 5 (exercise minimum) |
| p95_freshness_seconds | le | pre-registered by owner |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Checkpoint restart is not proof of event-ID deduplication or end-to-end latency. Require measured freshness and an agreed late-event policy.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
