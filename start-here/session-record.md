# Private session and decision record (blank template)

Copy this into an approved private folder outside the public repo. One record per session or meaningful decision. Do not paste customer secrets. This journal is not a new competency scorecard.

- Date / week / session:
- Actual minutes used:
- Competency IDs (assessment namespace):
- Mode (unassisted / assisted):
- Phase (rolling pre-module baseline / current):
- Prior exposure and conditions:
- Customer decision / challenge:
- My original response or hypothesis (artifact path):
- Options I considered and why:
- AI assistance actually used (none, skill, model/version, context, trace path if authorized):
- Specialist work actually requested / completed:
- Official claim, URL, scope/date:
- Experiment type (paper / synthetic offline / authorized live / blocked):
- Expected vs observed output, artifact/hash and failure:
- Unknowns, risks, dissent and what changes my decision:
- My conditional recommendation:
- Evidence artifact references for independent review:
- Reviewer / review status (blank until real review):
- Next action / remediation:
- Actual proficiency level: leave blank until supported by V3.8 independent review.

## Existing assessment workflow (no fabricated review)
```bash
mkdir -p "$HOME/workbench-assessment"
python3 competency-assessment/assessment.py template --candidate learner --mode unassisted --phase baseline --out "$HOME/workbench-assessment/baseline-un.json"
python3 competency-assessment/assessment.py template --candidate learner --mode assisted --phase baseline --out "$HOME/workbench-assessment/baseline-ai.json"
python3 competency-assessment/assessment.py challenge C01
```
Use fresh paths if records exist. Maintain separate current bundles (phase current) only for actual review. Retain artifacts within private bundle folder as required by the [review protocol](../competency-assessment/review-protocol.md). After independent reviewer completes entries:
```bash
python3 competency-assessment/assessment.py assess "$HOME/workbench-assessment/baseline-un.json" --out "$HOME/workbench-assessment/report-un.json"
```
Use the existing [Excel tracker](../competency-assessment/models/workbench-v3.8-competency-tracker.xlsx) as a manual mirror, not evidence validator. Pending and blocked are not L0. Track baseline dates and learning exposure; no scores from course completion or synthetic fixture outputs.
