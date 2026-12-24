# Evidence and red-team gates
Audience: SA, review board, specialists. Inputs: proposed ADR, requirements and evidence ledger. AI-12 challenges; it cannot independently verify.

1. Requirement traceability: every claim mapped to actual customer need and owner.
2. Documentation: exact official section, checked date, cloud/region, runtime, tier, GA/preview and compatibility; unknowns not commitments.
3. Security: identity paths, private connectivity, residency, direct access, threat model, negative tests.
4. Correctness: representative workload, reconciliation, semantics and replay.
5. Performance/economics: same workload and SLA, repeated runs, real usage and rate scope; compare simpler alternative.
6. Reliability: failure, restore, RPO/RTO, monitoring, operational owner.
7. Commercial: assumptions, exclusions, risk, budget, procurement and authorized sign-off.

For each, record falsifier, evidence ID, severity, owner, due date and disposition. Block if mandatory evidence absent or failed. Conditional recommendation only for non-blocking gaps with explicit owners. Independent verification = documentation, reproducible measurements or qualified human review; AI agreement is not evidence. Red-team disagreement: CISO blocks unsafe path even if CFO prefers low cost; FinOps challenges unsupported savings; engineering may prefer incumbent. Escalate to appropriate customer decision rights. Completion: signed gate record and dissent. Reuse per ADR.
