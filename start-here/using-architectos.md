# Use ArchitectOS — customer engagement path

Use this when a customer task arrives, even before the entire learning roadmap is complete. Do not present the training workbench as production tooling, official vendor endorsement or proof of personal expertise. Begin with a sanitized brief and only the relevant module.

| If your task is... | Start here | AI / specialist route | Deliverable / human gate |
|---|---|---|---|
| Qualify opportunity | [S0/S1 playbook](../presales-execution/README.md) | AI-08; customer and industry owner | Sponsor, desired outcomes, mandatory constraints and unknowns |
| Design architecture | [KB](../knowledge-base/README.md), [reference architectures](../docs/04-reference-architectures/README.md) | AI-01/04/05/07/14, platform/security specialists | Options, ADRs, risks and actual review; draft only |
| Answer RFP or compare platforms | [Procurement examples](../presales-execution/public-rfps/README.md), [competitive framework](../docs/14-competitive-intelligence/platform-evaluation.md) | AI-09/11; procurement/commercial | Clause compliance and exceptions; unknown mandatory item blocks bid |
| Prepare demonstration | [Lab catalog](../architecture-validation-labs/README.md), [industry guide](../industry-accelerators/README.md) | AI-02/03/07; engineering | Rehearsed story and clearly scoped observed outputs |
| Design PoV | [PoV worked example](../presales-execution/worked-utility/pov.md), [evidence contract](../architecture-validation-labs/evidence-contract.md) | AI-10/12; independent evidence reviewer | Approved representative test scope, acceptance and budget; fail/blocked disclosed |
| Defend TCO or business case | [V3.5 toolkit](../commercial-intelligence/README.md) | AI-06/13; finance | Matched workload, effective rates, downside and commercial approval |
| Handoff | [S7 worked handoff](../presales-execution/worked-utility/handoff.md), [validation](../validation/README.md) | presales-orchestrator; responsible engineers | Requirements trace, commitments, risks, owner and approved next step |

The stage IDs are the existing S0–S7 routes in [stage-routing.json](../presales-execution/stage-routing.json). Industry choices: [energy and utilities](../energy-utility-accelerator/README.md); [banking, insurance, manufacturing, retail, healthcare and telecommunications](../industry-accelerators/README.md). Use the original [15 context templates](../docs/16-context-engineering/) selectively.

## Safe working sequence
1. Human lead writes outcome, decision, alternatives, constraints, owner, known evidence and unknowns. Sanitize; store actual material in an approved private location, never public Git. Do not pass confidential data to unapproved AI tools.
2. Read AGENTS.md. Select one or two targeted skills first. Ask for source-backed options, assumptions, dissent and specialist test handoff; use the council only if complexity warrants. Codex custom agents inherit parent permissions; read-only role text is not separate sandbox enforcement. Do not grant broad tools or credentials.
3. Validate official claim applicability and feature lifecycle. Commission authorized specialist experiments with exact scope, expected results, data, budget, negative tests and failure evidence. Reference [V3.3 handoff](../evals/handoff-contract.md), [V3.4 lab evidence](../architecture-validation-labs/evidence-contract.md) and [specialist contracts](../specialist-engineers/README.md).
4. Challenge both the selected architecture and incumbent. A second AI opinion is not independent evidence. Human reviewer confirms actual artifacts and applicability; authorized owners approve real decisions. Record no-go or conditional next step where evidence is missing.
5. Save decision log, proposal and evidence privately; review before any release. No autonomous outreach, submission, spend, production or approval. Use this workflow to develop competency evidence only when independent reviewer confirms actual contribution.

## First practice engagement — no cloud or AI calls
```bash
python3 orchestration/workbench.py plan examples/utility
python3 orchestration/workbench.py validate examples/utility
```
The second command is expected to exit 2 (BLOCKED); 21 original evidence requirements remain missing. Do not change the sample dossier or weaken the policy.

For a live council smoke follow [Mac runbook](../evals/mac-runbook.md); review one skill and one integrated council case before broader evaluations. Model calls require explicit budget, clean checkout, authentication and available model. For actual customer engagements use a separate authorized private dossier, not the fictional sample. Use the existing orchestration init/plan/validate/digest process only after checking privacy and approval boundaries.

## Reusable prompt
```text
Use $presales-orchestrator for this authorized, sanitized engagement.
Decision: [what decision is needed]
Business outcome and owner: [known]
Requirements and mandatory constraints: [known]
Current state, alternatives and evidence: [known]
Unknowns: [list]
Scope: [cloud/region/runtime/tier if known; otherwise unknown]
Return: options, scoped official references, tradeoffs, dissent, evidence plan,
specialist handoffs, commercial implications, blockers and conditional recommendation.
Do not invent facts, live execution, results, rates or approvals.
Read-only analysis; no deployment, spend, commits, file writes or customer commitments.
```
Record what actually happened; do not confuse a plan or model output with expert execution.
