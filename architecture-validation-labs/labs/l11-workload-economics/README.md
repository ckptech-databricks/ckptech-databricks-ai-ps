# L11 — Workload economics

**Architecture decision:** Estimate unit cost from scoped usage and approved commercial rates.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C22, C23, C07; V3.2 requirements R4, stages S6; candidate gate topics performance-economics, commercial. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L11 --out "$HOME/workbench-labs/L11-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills finops-tco-advisor and subagent candidates commercial_advisor. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Authorized billing owner exports only scoped usage rows with explicit workspace/job/date, unit and correction semantics. Join actual rates and applicable cloud charges in private finance workflow; reconcile invoice and successful units.

Starter: [sql/L11.sql](../../sql/L11.sql) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| unpriced_rows | eq | 0 (exercise minimum) |
| unreconciled_amount | le | pre-registered by owner |
| successful_units | ge | 1 (exercise minimum) |
| cost_per_success | le | pre-registered by owner |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Do not compare DBU quantities across SKUs or units, or treat list price as effective cost. Require approved rates and avoid double counting.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
