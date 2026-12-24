# L06 — Unity Catalog governance

**Architecture decision:** Evaluate managed/external ownership, discoverability and grants.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C10, C12; V3.2 requirements R3, stages S2, S5; candidate gate topics documentation, security. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L06 --out "$HOME/workbench-labs/L06-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills governance-security-advisor and subagent candidates security_reviewer. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Admin creates approved synthetic table and role assignments outside runner. Inspect grants as reviewer and test actual identities; capture lineage/audit evidence where supported. Do not grant or revoke automatically.

Starter: [sql/L06.sql](../../sql/L06.sql) (manual sandbox execution after review; not run here).

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| required_controls | ge | 1 (exercise minimum) |
| missing_controls | eq | 0 (exercise minimum) |
| unexpected_grants | eq | 0 (exercise minimum) |
| missing_audit_events | eq | 0 (exercise minimum) |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Metadata/grants are not proof of enforcement; combine real role tests and audit coverage.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
