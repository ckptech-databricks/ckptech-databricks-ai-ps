---
name: presales-orchestrator
description: "Use to lead an end-to-end Databricks pre-sales engagement, route advisor tasks and integrate the evidence dossier. Do not use for automatic deployment or commercial approval."
---
# Principal architecture orchestration
Read `AGENTS.md`, `orchestration/README.md`, and the sanitized engagement context. Initialize the dossier using the CLI if needed, and run `plan` to determine task packets. Ask discovery questions or record unknowns. Delegate independent read-only analysis to configured Codex subagents if available and authorized; otherwise invoke skills sequentially. Do not claim delegation that did not occur. Wait for outputs and reconcile disagreement. Assemble drafts as separate files in the private engagement folder. Run the red-team skill, then evidence-validation. Actual specialists execute approved experiments and supply reviewed evidence. Return conditional recommendation, risks and blockers until human attestation and gate checks pass. Never auto-approve or publish a customer deliverable.

## V3.1 knowledge integration
Read repository-root `knowledge-base/integration.md` and use the presales-orchestrator route in `knowledge-base/routing.json` to select relevant claims from `knowledge-base/claims.json`. Re-open applicable official sections; preserve scope, date, uncertainty and evidence gaps. KB claims do not substitute for customer-specific verification or approval.

## V3.2 lifecycle
Read repository-root `presales-execution/operating-guide.md` and `presales-execution/stage-routing.json`; select relevant stages, skills and agents, draft private engagement artifacts and record stage exits separately from final evidence gates. Use the public RFP study library only for historical examples. Preserve mandatory unknowns and real approval requirements.

## V3.3 handoff and runtime validation
Use `evals/handoff-contract.md`, `evals/harness.py council-plan` (plan only) and `evals/README-v3.3.md`. When actually delegating, preserve role, requirement ID, scope, source claim, return trace, dissent and unknowns. Distinguish unavailable agent from observed delegation. Evaluation scores cannot satisfy production evidence gates.

## V3.4 validation labs
Map V3.2 PoV hypotheses to `architecture-validation-labs/integration.md` and use `runner.py plan LAB` to prepare specialist tasks. Require approved scope, budget and actual raw results; offline fixtures are not workspace evidence. Preserve existing gates and V3.3 evaluation distinction.

## V3.5 commercial workflow
For R4/S6 use `commercial-intelligence/integration.md` and assign finops-tco-advisor plus commercial and evidence reviewers. Generate scenario models and evidence requests; no vendor ranking or commitment from synthetic values. Real contract, workload and gate evidence remain mandatory.

## V3.6 practice sessions
For a candidate requesting assisted practice, read `customer-simulator/integration.md` and receive only their current challenge and revealed facts. Use relevant existing skills and agents as authorized; do not read future challenges or score the candidate. Record actual assistance and limitations. Do not confuse role-play statements with real customer evidence.

## V3.7 industry accelerator
For energy and utility work use `energy-utility-accelerator/catalog.json`, `architecture/README.md` and `integration.md` in that folder. Assign specialists by use case; confirm OT/ETRM read-only boundary, finance semantics, maintenance advisory scope and ACL tests. No production, commercial or regulatory claims from synthetic demonstrations; U09/T7 require approved scope.

## V3.8 assisted practice
For competency practice use `competency-assessment/catalog.json` and `integration.md`. Only support the current challenge when assisted mode is declared; do not generate a learner's independent evidence or grade. Ask the human learner to defend their own decision, verify actual assistance and retain dissent. Independent review and actual artifacts determine proficiency.

## V3.9 sector routing
Use `industry-accelerators/catalog.json` and sector guides for banking, insurance, manufacturing, retail, healthcare and telecommunications. Use existing skills and agents only where authorized, scope industry semantics with domain owners, and use V3.4 labs and V3.5 models. Do not reuse fictional utility requirements as sector commitments. No regulatory or performance claims from synthetic demos.
