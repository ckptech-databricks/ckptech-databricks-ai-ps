# Week 1 — start learning and using ArchitectOS (15 hours)

Aim: independently explain Databricks platform boundaries, compare credible alternatives, supply useful AI context and defend a conditional recommendation. Original targets C01 enterprise architecture, C02 Databricks platform architecture, C03 AI context engineering are unchanged. Target L4 is aspirational, not awarded this week by attendance.

## Reading order (official pages checked 2026-12-25)
| Reading | Selective focus | What you must explain |
|---|---|---|
| [Databricks Fundamentals](https://www.databricks.com/training/catalog/databricks-fundamentals-2206) | Lakehouse, platform capabilities, unified governance and workspace tour | What business problem is solved and what is not |
| [Databricks foundations](https://docs.databricks.com/aws/en/getting-started/starter-journey/before-you-start/foundations) | Account, workspace, metastore and planes | Who owns which boundary |
| [High-level architecture](https://docs.databricks.com/aws/en/getting-started/high-level-architecture) | Control plane, classic and serverless compute planes, workspace storage | Where compute runs, where data lives, what changes with execution model |
| [Compute selection recommendations](https://docs.databricks.com/aws/en/compute/choose-compute) | Job, pipeline and SQL workload recommendations | Why workload constraints matter |
| [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog) | Securable objects, access and lineage | Governance vs physical storage and actual enforcement |
| [Network reference architecture](https://docs.databricks.com/aws/en/security/network/deployment-architecture) | Classic and serverless paths | Why the same network route cannot be assumed |

The public course catalog and documentation pages were reviewed; exact video durations/access behind Academy login were not verified. Use selected sections inside the timebox. Optional Fundamentals accreditation is not required for Week 1 and is not proof of architectural mastery. AWS documentation is used for illustration only; recheck the selected cloud and scope.

## Session 1 — Independent baseline and foundations (3h)
- 20 min: answer [first practical assessment](../docs/01-learning-roadmap/first-practical-assessment.md) closed-book before reading worked answers or using AI. Save actual response privately.
- 25 min: separate assisted initial response using the same fictional problem (or reviewer-selected equivalent); record assistance, prior exposure, and unavailable tools. Do not treat this as unassisted.
- 60 min: selected Databricks Fundamentals content.
- 45 min: foundations/high-level architecture and a simple component map.
- 30 min: explain account/workspace/metastore and storage/compute/control boundaries aloud without AI; record questions and a source ledger.
If AI access is not ready, defer the assisted baseline rather than invent one; use the time to study and disclose that subsequent attempt is post-exposure.

## Session 2 — Architecture decision (3h)
45 min: write five discovery questions for fictional utility; constraints and evidence unknown. 45 min: read compute and Unity Catalog sections. 60 min: sketch incumbent improvement and Databricks coexistence alternatives; compare classic/serverless only if applicable. 30 min: document tradeoffs, risks and what evidence changes the recommendation. Do not read the worked utility response until initial answers are saved.

## Session 3 — AI-assisted design and bounded experiment (3h)
30 min: local runtime check; 45 min: prepare sanitized context and use the relevant advisor; 75 min: inspect L01 plan and an approved workspace compute option, or run offline L01 if access unavailable; 30 min: compare predicted behavior with actual evidence and record limitations. No workspace provisioning by default. AI can draft alternatives and test procedures; you decide what to validate.

From repository root (Python 3.11+, substitute python3.11 if needed):
```bash
git pull --ff-only origin main
python3 --version
codex --version
codex login status
python3 evals/harness.py check
python3 architecture-validation-labs/runner.py plan L01
mkdir -p "$HOME/workbench-labs"
python3 architecture-validation-labs/runner.py offline L01 --out "$HOME/workbench-labs/week01-01"
```
Use a unique output folder. Offline is not an actual compute benchmark. If authenticated and permissions inspected, open `codex --sandbox read-only` in a clean dedicated public-only checkout. Ask the following (no file modifications):
```text
Use $databricks-architecture-advisor.
Read AGENTS.md and the current Week 1 source references.
For the fictional Meridian Grid & Energy problem, compare my two alternatives.
Use only the sanitized requirements I supply; mark unknown cloud, region and workload.
Explain mechanism, tradeoffs, controls and what evidence would reverse each choice.
Give an evidence-backed test plan, not a deployment. No file writes, spend or live cloud calls.
Do not claim skill/subagent invocation unless observed.
```

## Session 4 — Challenge and customer defense (3h)
45 min: network reference and security implications; 45 min: red-team assumption that classic and serverless share identical paths; 45 min: one customer objection rehearsal (why not incumbent?); 45 min: optional first live Codex skill smoke using [verified evaluation runbook](../evals/mac-runbook.md), only if authorized, model available and time/budget permits. No need to execute all 44 cases; defer council test if time runs out. Actual traces, not model self-report, establish execution. If auth/tools unavailable, record blocked and use manual paper reasoning.

## Session 5 — Evidence and reassessment (3h)
60 min: finalize 1–2 page architecture options memo. 45 min: unassisted and assisted reassessment in separate attempts; use equivalent new questions as reviewer allows. 45 min: assemble actual evidence and request independent review using [assessment protocol](../competency-assessment/review-protocol.md). 30 min: remediation and next-week gap priorities. If reviewer unavailable, retain pending state; no awarded level.

## Final memo checklist
- Customer outcome, five discovery questions and named roles (fictional).
- At least two credible options, including incumbent improvement, with data/compute/governance boundaries.
- Cloud/region/tier and workload unknowns; no invented performance or rates.
- A falsifiable experiment and reversal condition per option.
- What you own, what AI drafted and what a specialist must verify.
- Conditional recommendation and next step; separate sources, observations and gaps.

Only actual independently reviewed evidence can establish competency. Timeboxing is intentional: not every course video, evaluation case or lab is required in Week 1. See [private record template](session-record.md).
