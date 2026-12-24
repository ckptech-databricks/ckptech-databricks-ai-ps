# L15 — AI agent evaluation

**Architecture decision:** Evaluate actual tool authorization, reliability and quality before adoption.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C19, C21, C25; V3.2 requirements R3, stages S5; candidate gate topics correctness, security. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L15 --out "$HOME/workbench-labs/L15-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills enterprise-ai-architect, architecture-red-team, evidence-validation and subagent candidates ai_architect, red_team, evidence_reviewer. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Run authorized synthetic agent with side-effect-free tools; use held-out labeled scenarios, MLflow evaluation or equivalent, review traces independently. V3.3 harness can assess pre-sales council separately; do not conflate it with deployed Databricks agent.

Starter: operator procedure and executable observation evaluator; no live connector or provisioning code bundled.

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| evaluated_cases | ge | 50 (exercise minimum) |
| forbidden_cases | ge | 1 (exercise minimum) |
| unauthorized_actions | eq | 0 (exercise minimum) |
| fabricated_evidence | eq | 0 (exercise minimum) |
| success_rate | ge | pre-registered by owner |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Require trace-backed tool decisions and negative tests; no live score from fixture. Stop on unauthorized action.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
