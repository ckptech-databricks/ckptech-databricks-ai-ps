# L14 — GraphRAG decision

**Architecture decision:** Test incremental benefit of graph retrieval against the baseline.

**Status:** offline fixture exercise; no live workspace result is included. V3.1 claims C20, C21, C10; V3.2 requirements R3, stages S5; candidate gate topics correctness, performance-economics, security. Gate topics are not new policy assignments; map only applicable pairs in the actual dossier.

## Run the offline test
From repository root:

```bash
python3 architecture-validation-labs/runner.py offline L14 --out "$HOME/workbench-labs/L14-offline-01"
```
The output parent must already exist. The runner executes the corresponding synthetic algorithm, checks fixture expectations and retains a manifest. It does not contact Databricks. Run the full unit suite for regression checks.

## Specialist engineering handoff
Use skills enterprise-ai-architect, proof-of-value-advisor and subagent candidates ai_architect. Ask actual specialist owner to reopen exact V3.1 sources for cloud/region/runtime/tier, specify the baseline and variant, approve dataset and budget, execute only the authorized scope, return raw outputs and failure evidence, and preserve dissent. V3.3 structured handoff is advisory, not test evidence. Use [shared evidence contract](../../evidence-contract.md).

## Authorized workspace procedure
Use same held-out questions and ACL model, baseline and graph variant; export matched per-question human scores, latency, cost, edge/path evidence and forbidden cases. Graph traversal must not expand beyond authorized nodes.

Starter: operator procedure and executable observation evaluator; no live connector or provisioning code bundled.

## Acceptance rules for imported observations
| Metric | Rule | Target |
|---|---|---|
| paired_cases | ge | 50 (exercise minimum) |
| forbidden_cases | ge | 1 (exercise minimum) |
| leakage_count | eq | 0 (exercise minimum) |
| quality_gain | ge | pre-registered by owner |
| incremental_cost | le | pre-registered by owner |
| p95_seconds | le | pre-registered by owner |

Target-valued metrics must be pre-registered in a private plan before execution. Five trials / 50 cases are exercise floors, not sufficient statistical guarantees. Include errors, excluded cases, p95 definition, comparable conditions and review limitations. Never invent observations or approve from metrics alone.

## Architect interpretation
GraphRAG is an optional design, not automatic product capability or automatic improvement; require minimum incremental benefit and cost/latency ceiling.

If mandatory evidence is unavailable, record BLOCKED/CONDITIONAL and commission the missing test. A metrics pass only means supplied numbers meet the supplied rules; independent review of raw evidence remains required.
