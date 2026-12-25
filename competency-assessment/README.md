# V3.8 — AI-augmented principal architect competency assessment

32 existing competencies, original targets, original 180-hour allocation. No actual learner score. Independent review and evidence, not course completion, determines level. [Original matrix](../docs/02-competency-framework/competency-matrix.csv) and [rubric](../docs/02-competency-framework/assessment.md) preserved.

![Assessment workflow](../images/competency-assessment-workflow.svg)

- [Excel competency tracker](models/workbench-v3.8-competency-tracker.xlsx): Guide, Dashboard, Unassisted, AI Assisted, History, Challenge Map. Editable reviewed inputs; formula-driven status, gap, change and coverage. Workbook is a manual mirror, not authoritative evidence validation.
- [32 practical challenges](challenges.md), [review protocol](review-protocol.md), [integration](integration.md), [status](status.md).

## Run on Intel Mac (Python 3.11+)
```bash
mkdir -p "$HOME/workbench-assessment"
python3 competency-assessment/assessment.py check
python3 competency-assessment/assessment.py challenge C01
python3 competency-assessment/assessment.py template --candidate learner --mode unassisted --phase baseline --out "$HOME/workbench-assessment/baseline-un.json"
```
Complete challenges and retain actual artifacts in same private bundle folder. Independent reviewer fills template (blank rows stay unassessed). Run `assess PRIVATE_REVIEW.json` with optional --out NEW_PRIVATE_REPORT.json. Use `progress --baseline PRIVATE_BASELINE.json --current PRIVATE_CURRENT.json` for same-mode progress, and `compare-modes --unassisted PRIVATE_UN.json --assisted PRIVATE_AI.json` for coverage and gaps, not causal AI uplift. Commands revalidate raw bundles; no automatic grade or certification. All outputs private. See [review protocol](review-protocol.md).

Baseline and current are distinct within each mode; never substitute one for the other. Start with unassisted and then assisted practice in separate sessions. An L3/L4 target is aspirational until supported by actual evidence. Current workbook inputs blank. No live model calls; use V3.3 on your authenticated Mac for actual AI evidence and V3.6 for practice transcript. Never infer skill execution from a config or synthetic fixture.
