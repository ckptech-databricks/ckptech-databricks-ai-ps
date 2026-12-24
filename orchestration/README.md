# Run an engagement (local, Python 3.11+)
No API key or cloud account is required for the deterministic planner and validator. Run from the repository root. Codex or ChatGPT can use the skills to perform analysis; this CLI creates work packets, not model calls.

```sh
python3 orchestration/workbench.py init engagements/utility --id utility-001
# Edit engagement.json: sanitized scope, workload tags, requirements, reviewer roster, risks.
python3 orchestration/workbench.py plan engagements/utility
python3 orchestration/workbench.py validate engagements/utility
python3 orchestration/workbench.py digest engagements/utility
```
For the included fictional exercise: `python3 orchestration/workbench.py plan examples/utility`; `python3 orchestration/workbench.py validate examples/utility` intentionally exits 2 (blocked).

In local Codex open the repository root, trust it only after inspecting configuration, and ask: `$presales-orchestrator Lead examples/utility. Use read-only subagents for architecture, security, AI and FinOps; return separate drafts and blockers. Do not attest or approve.` If not supported, use each skill manually. No live deployment, automatic spend or autonomous approval.

## Lifecycle
Intake → deterministic routing → discovery → advisor drafts → specialists/experiments → red team → evidence validation → human decision. Parallel tasks are draft-only; the parent merges results. `plan` prints stage/skill/agent assignments. `validate` reads dossier records and verifies structural policy; exit 0 means records satisfy local policy, exit 2 means blocked. This is an advisory local gate, not a tamper-proof authorization system. Human review of content/identity, signed approvals or enterprise access controls must be provided externally. Real customer material belongs outside public Git.

See [validation](../validation/README.md), [runtime refs](runtime-references.md) and [specialists](../specialist-engineers/README.md).

## Permission boundary
Custom subagents inherit the parent session permissions; read-only agent instructions are not sandbox enforcement. Select a read-only parent session for analysis, then review and save drafts separately or explicitly authorize a workspace-write session. Do not grant broad cloud access.
