# L05 — CDC and ETRM reconciliation

**Architecture decision:** Validate latest-version upserts and idempotent replay without changing source.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C14, C16, C18; V3.2 requirements R2, stages S2, S5; candidate gate topics correctness. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L05 --out "$HOME/workbench-labs/L05-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills delta-optimization-advisor, migration-strategy-advisor and subagent candidates data_performance. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Execute MERGE twice against a new synthetic target; source keys deduplicated by sequence; compare expected rows and deleted state. Include separate authorized test for delete/late arrival semantics before production.

Starter: [sql/L05.sql](../../sql/L05.sql) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| mismatch_count | eq | 0 (exercise minimum) |
| replay_difference | eq | 0 (exercise minimum) |
| duplicate_keys | eq | 0 (exercise minimum) |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
A stable replay and reconciled output support the design, not proof of source connector or financial semantics.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
