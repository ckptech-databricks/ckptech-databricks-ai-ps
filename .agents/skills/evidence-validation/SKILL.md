---
name: evidence-validation
description: "Use to verify technical claims, evidence ledger, test records and human approvals. Do not use to fabricate evidence or certify production readiness."
---
# Evidence validation
1. Read `validation/README.md`, `orchestration/policy.json` and `docs/18-validation-red-team/quality-gates.md`.
2. Inspect each requirement's material claims and applicable gate policy. Reopen exact official source sections and record environment, date and scope. For experiments inspect raw artifacts, command, environment, measured values, threshold and repeatability. Compare to the customer's signed requirement; record contradictions or failed tests. AI responses are not evidence.
3. Require actual distinct human reviewers in authorized roster, never populate attestations from AI outputs. Inspect each reviewer's evidence and decision. Check source currency and unresolved risks.
4. Run `python3 orchestration/workbench.py validate <engagement-directory>`. Read the report; a structural pass is not independent verification. Never change policy or dossier to bypass a missing record. Return blockers and owners; request human approval only after evidence review.

## V3.1 knowledge integration
Read repository-root `knowledge-base/integration.md` and use the evidence-validation route in `knowledge-base/routing.json` to select relevant claims from `knowledge-base/claims.json`. Re-open applicable official sections; preserve scope, date, uncertainty and evidence gaps. KB claims do not substitute for customer-specific verification or approval.
