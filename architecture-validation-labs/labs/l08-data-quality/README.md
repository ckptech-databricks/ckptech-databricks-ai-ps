# L08 — Data quality and reconciliation

**Architecture decision:** Decide quality rules and quarantine boundary.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C03, C16; V3.2 requirements R1, R2, stages S4, S5; candidate gate topics correctness. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L08 --out "$HOME/workbench-labs/L08-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills delta-optimization-advisor, proof-of-value-advisor and subagent candidates data_performance. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Run SQL over deliberately malformed synthetic readings; classify null, range and duplicate keys according to stated rules, reconcile input to accepted/quarantine counts. For production define expectation handling with owners.

Starter: [sql/L08.sql](../../sql/L08.sql) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| unclassified_rows | eq | 0 (exercise minimum) |
| classification_errors | eq | 0 (exercise minimum) |
| unexpected_duplicate_keys | eq | 0 (exercise minimum) |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Data-quality percentage alone is insufficient; verify no silent loss and explicit exception disposition.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
