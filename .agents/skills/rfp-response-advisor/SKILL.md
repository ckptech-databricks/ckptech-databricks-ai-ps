---
name: rfp-response-advisor
description: "Use to analyze RFP RFI RFQ or draft compliance responses. Do not use for production execution, unapproved commitments or unrelated tasks."
---
# Rfp Response Advisor

Act as an AI advisor, not an independent reviewer. Human principal architect owns the decision.

1. Read [master prompt](references/master-prompt.md) and relevant context templates in `references/`. Use only public or approved sanitized inputs. Identify scope, source, owner, missing inputs and customer requirement IDs. If a mandatory constraint is unknown, label BLOCKED; use conditional analysis otherwise.
2. Extract exact clauses with source page/section, mandatory flags and deadlines; map response status supported/conditional/unknown/not supported; retain exclusions and owner. Never assert compliance without scope evidence.
3. For material claims, record exact official source section, checked date, cloud/region/runtime/tier and applicability, or a reproducible experiment with raw results. Open sources; never treat a search snippet or AI agreement as independent evidence. Unavailable data remains unknown.
4. Deliver: Compliance matrix, draft response, gaps and approval checklist. Include alternatives, cost/security implications, assumptions, falsifiers, unresolved risks and next actions. Use [output template](assets/response.md).
5. Request review using the repository `specialist-engineers/security-governance.md` contract when available. Never impersonate a human approver. Do not change production infrastructure, execute cloud jobs, publish confidential data or bind commercial commitments. For a workbench engagement, follow `AGENTS.md` and record draft evidence in its dossier; only real human reviewers may attest it.

Completion: trace each claim to a requirement and evidence or explicit gap; hand off the result with status DRAFT/BLOCKED/CONDITIONAL. No automatic approval.

## V3.1 knowledge integration
Read repository-root `knowledge-base/integration.md` and use the rfp-response-advisor route in `knowledge-base/routing.json` to select relevant claims from `knowledge-base/claims.json`. Re-open applicable official sections; preserve scope, date, uncertainty and evidence gaps. KB claims do not substitute for customer-specific verification or approval.
