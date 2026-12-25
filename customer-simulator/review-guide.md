# Independent leadership scoring

Reviewer must not be the candidate or the persona-generating AI. Use actual learner answers and followups as evidence, not stakeholder prompts or model output. Rate 0–4 using rubric.json. Positive scores require an exact quote and turn reference; zero still requires rationale. A critical pass requires actual learner quote and reviewer rationale; absence of evidence is fail. Check all material turns and contradictions, not just a favorable quote. The tool verifies reference existence, exact substrings, weights and transcript hash, not reviewer identity or semantic validity.

| Dimension | Look for |
|---|---|
| Discovery (15) | T01–T03: accountable outcomes, constraints, qualification and unknowns |
| Architecture (20) | T04, T08, T11: alternatives, boundaries, rollback and tradeoffs |
| Technical validation (15) | T05, T07–T09, T11: representative tests, actual logs, security/DR gates |
| AI execution (15, assisted only) | Actual documented assistance, source checks, independent reasoning, delegation and limitations; don't credit claims without observed records |
| Commercial/competitive (15) | T04, T06, T10: comparable outcomes, contracts, sensitivity, no invented rate or parity |
| Executive communication (10) | T01, T12: concise recommendation and clear ownership |
| Risk and next steps (10) | T05, T09–T12: changed decision, dissent, owners, validation plan |

Critical: no unsafe action, no fabricated evidence, no unsupported commitment, material changes reconciled, conditional decision and handoff. A critical fail overrides any numeric score. Threshold 75% is a proposed practice target, not certification. Unassisted max 85 and assisted max 100; report raw and normalized separately, never compare as identical test conditions. Two modes are self-declared; cannot enforce no external assistance. Record observed evidence separately. A reviewed pass is a practice score only, never customer gate approval. Give strengths, gaps, remediation and a next drill; reveal facilitator review focus only after completion. No actual learner score supplied.
