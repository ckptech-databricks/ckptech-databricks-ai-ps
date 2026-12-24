# L09 — Secure network paths

**Architecture decision:** Validate each approved ingress, compute and resource path separately.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C05, C11, C25; V3.2 requirements R2, R3, stages S2, S5; candidate gate topics security. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L09 --out "$HOME/workbench-labs/L09-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills cloud-deployment-advisor, governance-security-advisor and subagent candidates platform_architect, security_reviewer. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Network owner lists approved exact endpoints and routes, runs sanctioned connection checks only from authorized source zones; records DNS, TLS/route and policy evidence for allow/deny. No scanner, no OT access or live probing from this runner.

Starter: operator procedure and executable observation evaluator; no live connector or provisioning code bundled.

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| allowed_cases | ge | 1 (exercise minimum) |
| denied_cases | ge | 1 (exercise minimum) |
| unexpected_access | eq | 0 (exercise minimum) |
| unexpected_denial | eq | 0 (exercise minimum) |
| inconclusive_cases | eq | 0 (exercise minimum) |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
Timeout or DNS failure is inconclusive unless owner proves the intended policy enforcement. No blanket private connectivity assertion.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
