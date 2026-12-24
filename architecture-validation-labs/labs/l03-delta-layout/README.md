# L03 — Delta layout optimization

**Architecture decision:** Choose a layout using scan and maintenance tradeoffs.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C13, C14; V3.2 requirements R1, R4, stages S2, S5; candidate gate topics correctness, performance-economics. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L03 --out "$HOME/workbench-labs/L03-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills delta-optimization-advisor and subagent candidates data_performance. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Use two new sandbox tables and the same generated rows. Compare unclustered and clustered layouts, run OPTIMIZE only on the new clustered table; capture plans, scan bytes, maintenance duration and cost. Verify runtime and table protocol.

Starter: [sql/L03.sql](../../sql/L03.sql) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| mismatch_count | eq | 0 (exercise minimum) |
| candidate_trials | ge | 5 (exercise minimum) |
| baseline_trials | ge | 5 (exercise minimum) |
| scan_bytes | le | pre-registered by owner |
| maintenance_seconds | le | pre-registered by owner |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
If correctness is equal, assess whether reduced scan costs offset write/maintenance costs; small dataset is not representative.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
