# Operating guide — stage gates

The lead SA owns the technical recommendation; the account owner owns opportunity process; customer sponsor owns business outcomes; security, delivery, legal and commercial owners approve their domains. AI drafts and challenges, never approves. Use existing [evidence protocol](../validation/README.md) and [knowledge workflow](../knowledge-base/evidence-workflow.md).

| Stage | Output | Exit decision |
|---|---|---|
| S0 Qualification | Sponsor, decision process, baseline, scope, constraints | Pursue discovery only; disqualify hard mismatch |
| S1 Discovery | Confirmed requirements, evidence, stakeholders, unknowns | Customer owner confirms scope or conditional |
| S2 Architecture workshop | Options, boundaries, ADRs, controls, gaps | Architecture draft only; no production approval |
| S3 RFP and competition | Clause matrix, exceptions, legal/commercial review | Bid/no-bid; unknown mandatory clause blocks submission |
| S4 Demonstration | Rehearsed persona story and observed results | Authorized sandbox only; failed demo disclosed |
| S5 Proof of value | Agreed gates, representative tests, raw evidence | All applicable evidence and real reviews; otherwise blocked |
| S6 Commercial and executive | Equal workload TCO, risk, decision, signed scope | No quote or production promise without approvals |
| S7 Delivery handoff | Requirements, commitments, open risks, acceptance, owners | No implementation until authorized; record actual handoff |

Stages can repeat or overlap; an earlier commercial discovery is not a binding offer. Every exit is DRAFT, CONDITIONAL, BLOCKED or approved by a real authorized owner. No mandatory unknown is converted to pass. Distinguish stage progression for exploration from final approval. All seven policy gates remain unchanged. Record objections, alternatives, dates and unresolved risks. The human lead selects only the relevant experts, delegates read-only tasks and reconciles dissent. If no agent runtime exists, work sequentially and disclose.

## Cadence
Before workshop: obtain cleared context, scope and decision rights. During: capture requirements and owners, not guesses. After: circulate draft notes privately for confirmation; log corrections and assign next action. At each gate: require artifact and reviewer, re-open official sources with cloud/region/tier/runtime, log actual tests only. At handoff: separate approved scope from proposed scope and contract exclusions.

## Stage/agent mapping
- **S0 Qualification:** skills customer-discovery-advisor; agents presales_advisor. Example: [qualification.md](worked-utility/qualification.md).
- **S1 Discovery:** skills customer-discovery-advisor; agents presales_advisor. Example: [discovery.md](worked-utility/discovery.md).
- **S2 Architecture workshop:** skills databricks-architecture-advisor, cloud-deployment-advisor, governance-security-advisor, migration-strategy-advisor, enterprise-ai-architect; agents platform_architect, security_reviewer, ai_architect. Example: [architecture.md](worked-utility/architecture.md).
- **S3 RFP and competition:** skills rfp-response-advisor, competitive-intelligence-advisor; agents presales_advisor, commercial_advisor. Example: [rfp-response.md](worked-utility/rfp-response.md).
- **S4 Demonstration:** skills spark-performance-advisor, delta-optimization-advisor, enterprise-ai-architect; agents data_performance, ai_architect. Example: [demo.md](worked-utility/demo.md).
- **S5 Proof of value:** skills proof-of-value-advisor, architecture-red-team, evidence-validation; agents data_performance, security_reviewer, red_team, evidence_reviewer. Example: [pov.md](worked-utility/pov.md).
- **S6 Commercial and executive:** skills finops-tco-advisor, executive-communication-advisor; agents commercial_advisor, evidence_reviewer. Example: [commercial-executive.md](worked-utility/commercial-executive.md).
- **S7 Delivery handoff:** skills presales-orchestrator, minimal-architecture-visuals; agents platform_architect, evidence_reviewer. Example: [handoff.md](worked-utility/handoff.md).

Cross-cutting: use presales-orchestrator for every engagement, evidence-validation and architecture-red-team before decisions, minimal-architecture-visuals for diagrams. For technical claims select relevant IDs from knowledge-base/claims.json, reopen their exact source sections, and record applicability. Competitor claims need separate official source verification. Human engineer contracts remain under specialist-engineers/.
