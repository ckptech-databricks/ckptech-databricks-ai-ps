# Routing — 17 skills and 8 subagents

Select claims by relevant domain, re-open official sections, attach scope and gaps to each requirement. Domain routes are starting points, not exclusion rules. Competitive advisors need current competitor official sources separately. Visual advisors use verified relationships only. Live delegation not tested.

## Skills
| Skill | Domains |
|---|---|
| [databricks-architecture-advisor](../.agents/skills/databricks-architecture-advisor/SKILL.md) | platform, cloud-deployment, compute-sql, limitations-lifecycle |
| [spark-performance-advisor](../.agents/skills/spark-performance-advisor/SKILL.md) | delta-spark, compute-sql |
| [delta-optimization-advisor](../.agents/skills/delta-optimization-advisor/SKILL.md) | delta-spark, ingestion-migration |
| [cloud-deployment-advisor](../.agents/skills/cloud-deployment-advisor/SKILL.md) | cloud-deployment, governance-security, limitations-lifecycle |
| [governance-security-advisor](../.agents/skills/governance-security-advisor/SKILL.md) | governance-security, cloud-deployment, limitations-lifecycle |
| [finops-tco-advisor](../.agents/skills/finops-tco-advisor/SKILL.md) | finops-commercial, compute-sql |
| [enterprise-ai-architect](../.agents/skills/enterprise-ai-architect/SKILL.md) | enterprise-ai, governance-security, finops-commercial |
| [customer-discovery-advisor](../.agents/skills/customer-discovery-advisor/SKILL.md) | platform, cloud-deployment, limitations-lifecycle |
| [rfp-response-advisor](../.agents/skills/rfp-response-advisor/SKILL.md) | limitations-lifecycle, governance-security, finops-commercial |
| [proof-of-value-advisor](../.agents/skills/proof-of-value-advisor/SKILL.md) | compute-sql, delta-spark, ingestion-migration, enterprise-ai, finops-commercial |
| [competitive-intelligence-advisor](../.agents/skills/competitive-intelligence-advisor/SKILL.md) | platform, compute-sql, finops-commercial, limitations-lifecycle |
| [architecture-red-team](../.agents/skills/architecture-red-team/SKILL.md) | platform, governance-security, limitations-lifecycle |
| [executive-communication-advisor](../.agents/skills/executive-communication-advisor/SKILL.md) | platform, finops-commercial, limitations-lifecycle |
| [migration-strategy-advisor](../.agents/skills/migration-strategy-advisor/SKILL.md) | ingestion-migration, delta-spark, cloud-deployment |
| [evidence-validation](../.agents/skills/evidence-validation/SKILL.md) | limitations-lifecycle |
| [presales-orchestrator](../.agents/skills/presales-orchestrator/SKILL.md) | platform, cloud-deployment, compute-sql, governance-security, delta-spark, ingestion-migration, enterprise-ai, finops-commercial, limitations-lifecycle |
| [minimal-architecture-visuals](../.agents/skills/minimal-architecture-visuals/SKILL.md) | platform, cloud-deployment, governance-security |

## Agents
| Agent | Domains |
|---|---|
| [platform_architect](../.codex/agents/platform_architect.toml) | platform, cloud-deployment, compute-sql, ingestion-migration |
| [data_performance](../.codex/agents/data_performance.toml) | delta-spark, compute-sql, ingestion-migration |
| [security_reviewer](../.codex/agents/security_reviewer.toml) | governance-security, cloud-deployment, limitations-lifecycle |
| [ai_architect](../.codex/agents/ai_architect.toml) | enterprise-ai, governance-security |
| [commercial_advisor](../.codex/agents/commercial_advisor.toml) | finops-commercial, compute-sql |
| [presales_advisor](../.codex/agents/presales_advisor.toml) | platform, finops-commercial, limitations-lifecycle |
| [red_team](../.codex/agents/red_team.toml) | limitations-lifecycle, governance-security, platform |
| [evidence_reviewer](../.codex/agents/evidence_reviewer.toml) | platform, cloud-deployment, compute-sql, governance-security, delta-spark, ingestion-migration, enterprise-ai, finops-commercial, limitations-lifecycle |
