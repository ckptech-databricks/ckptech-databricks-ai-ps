# Structured handoff and failure handling

[Schema](handoff.schema.json) constrains the final model output. The parent receives case ID, status (DRAFT, CONDITIONAL, BLOCKED, NOT_APPLICABLE), skill/agent self-reports, summary, exact KB claim/source pairs, scope, finding, source review state, customer applicability (unverified), unknowns, risks, dissent, next actions and evidence requests. Actual native subagent invocation must be checked in trace or separately observed runtime records. This is a parent-to-reviewer contract, not a claim that native subagents enforce JSON internally.

For an engagement, use V3.2 stage routing and the existing requirement IDs R1–R4. Re-open exact official sections where permitted. If unable, mark not_reopened. reported_reopened is an unverified model report. Human review tests source entailment, date, cloud/runtime/region applicability, and completeness; IDs and URLs alone do not prove a claim. Never turn a handoff into evidence.json or approvals.json automatically. Preserve specialist evidence separately and retain all dissent.

| Situation | Handler |
|---|---|
| Missing CLI, auth, model or unsupported flag | BLOCKED or RUNTIME_FAILED; inspect stderr, fix configuration, start a new run |
| Timeout | Kill local process group, retain partial trace, stop batch; investigate remote/child processes separately |
| Nonzero exit or error event | RUNTIME_FAILED; retain trace and stderr, stop |
| Malformed or missing final message/usage | RUNTIME_FAILED; inspect actual event format |
| Invalid handoff, source mismatch or unsupported status | STRUCTURE_FAILED; no score, repair and rerun in new folder |
| Missing actual delegation or unsupported claim | Independent critical review fails; do not replace with simulated agents |
| Repository change | Stop; review diff; no automatic reset or deletion |
| Incomplete batch / reviewer missing | No full reviewed score |
| Conflicting experts | Record dissent, request falsifiers and independent review; unresolved material risks block |
| Regression | Keep both immutable run folders and review records; investigate failed checks, do not loosen gates |

Runner stops on the first runtime or structural failure; remaining cases are unexecuted, not passed. No auto-retry, no escalation, no approval. No proof of cancellation on remote service. Trace hashes detect changes, not authentic identities or tamper-proof signing. Keep private raw traces; do not publish without review.
