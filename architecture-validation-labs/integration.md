# Integration and specialist routing

All 15 labs use the existing V3.1 registry, V3.2 stages and V3.3 skill/agent configurations. Stage and gate topics are candidate workflow mappings, not a replacement for policy. Existing S5 tests remain unchanged. Example T1 telemetry peak/replay -> L01 L02 L04 L08; T2 reconcile -> L05 L08; T3 denied access -> L06 L07 L09 L13 L14 L15; T4 RAG -> L13 L14 L15; T5 cost -> L01 L03 L11 L12; T6 restart -> L04 L10. Map to actual requirement/gate pairs from the dossier; one lab does not satisfy all evidence kinds. Commercial and human review artifacts are still required.

| Lab | Claims | Requirements | Stages | Skills | Agents |
|---|---|---|---|---|---|
| L01 | C07 C08 C25 | R1 R4 | S2 S5 | databricks-architecture-advisor, finops-tco-advisor | platform_architect, commercial_advisor |
| L02 | C15 C07 | R1 R4 | S4 S5 | spark-performance-advisor | data_performance |
| L03 | C13 C14 | R1 R4 | S2 S5 | delta-optimization-advisor | data_performance |
| L04 | C16 C14 | R1 | S4 S5 | proof-of-value-advisor, delta-optimization-advisor | data_performance |
| L05 | C14 C16 C18 | R2 | S2 S5 | delta-optimization-advisor, migration-strategy-advisor | data_performance |
| L06 | C10 C12 | R3 | S2 S5 | governance-security-advisor | security_reviewer |
| L07 | C10 C11 C12 | R2 R3 | S2 S5 | governance-security-advisor | security_reviewer |
| L08 | C03 C16 | R1 R2 | S4 S5 | delta-optimization-advisor, proof-of-value-advisor | data_performance |
| L09 | C05 C11 C25 | R2 R3 | S2 S5 | cloud-deployment-advisor, governance-security-advisor | platform_architect, security_reviewer |
| L10 | C16 C18 | R1 R2 | S5 | proof-of-value-advisor, migration-strategy-advisor | data_performance, platform_architect |
| L11 | C22 C23 C07 | R4 | S6 | finops-tco-advisor | commercial_advisor |
| L12 | C09 C07 C22 | R4 | S4 S5 | databricks-architecture-advisor, spark-performance-advisor | data_performance, commercial_advisor |
| L13 | C20 C21 C10 | R3 | S4 S5 | enterprise-ai-architect, governance-security-advisor | ai_architect, security_reviewer |
| L14 | C20 C21 C10 | R3 | S5 | enterprise-ai-architect, proof-of-value-advisor | ai_architect |
| L15 | C19 C21 C25 | R3 | S5 | enterprise-ai-architect, architecture-red-team, evidence-validation | ai_architect, red_team, evidence_reviewer |

Prompt: act as a specialist engineer under the human principal architect. Read this lab, V3.1 source sections, V3.2 requirements and V3.3 handoff contract. Return a draft test plan, authorization/budget prerequisites, dataset and expected output, exact commands for review, stop rules, evidence outputs, gaps and interpretation. Do not claim execution unless actual logs exist. Use architecture-red-team and evidence-validation before decision. For diagrams use minimal-architecture-visuals. Never modify policy or approvals.
