# Neutral platform evaluation
Audience: customer architecture board, SA, FinOps. Inputs: workload inventory, skills, deployment constraints, current contracts and equivalent benchmark. Official platform architecture summaries linked below; judgments are hypotheses, not universal claims.

| Dimension | Databricks | Snowflake | Microsoft Fabric |
|---|---|---|---|
| Foundation | lakehouse, compute/storage boundaries | managed storage, compute warehouses, cloud services | SaaS workloads over OneLake |
| Engines | Spark and SQL/Photon candidates | MPP warehouse, Snowpark options | workload-specific Spark, SQL and real-time engines |
| Engineering | complex pipelines candidate | SQL-centric and Snowpark candidate | integrated engineering and Data Factory candidate |
| SQL/BI | SQL warehouses and BI integration | SQL warehouses and BI ecosystem | warehouse and Power BI integration |
| Batch/stream | pipeline and streaming options | ingestion/streaming options | Data Factory/real-time options |
| Open formats | Delta and supported Iceberg interoperability | Iceberg options | OneLake Delta/Iceberg scope check |
| Governance/security | Unity Catalog plus cloud controls | platform roles/policies and controls | tenant/workspace/OneLake and governance controls |
| AI/GenAI | MLflow, retrieval, serving and agents | Snowflake AI capabilities, verify exact fit | Fabric data science and Microsoft AI integrations |
| Infrastructure | cloud-specific deployment choices | managed service on supported clouds | SaaS capacity and region constraints |
| Operations/productivity | flexibility vs platform skills | managed SQL experience vs workload constraints | integrated Microsoft workflows vs capacity governance |
| Migration | test Spark/SQL and data contracts | test SQL and semantics | test reports, pipelines and semantic models |
| Economics | SKU consumption and separate costs where applicable | credits/services and storage | capacity utilization and extra costs |

Strongest case for Databricks: diverse engineering and AI workloads on a governed lake; against: complexity/skills and operational fit may outweigh flexibility. Snowflake: SQL-oriented managed analytics and isolation; against: test suitability and economics for complex engineering/AI. Fabric: Microsoft-centric BI and integrated SaaS; against: validate capacity contention, deployment and integration constraints. Coexist when teams need distinct proven strengths and interface governance/cost is acceptable. Prefer additional benchmarking where any mandatory constraint or economics is unresolved.

```mermaid
flowchart LR
  A[Same sources] --> D[Databricks lakehouse + workload compute]
  A --> S[Snowflake storage + warehouses]
  A --> F[Fabric OneLake + workloads]
  D --> R[Same correctness, SLA and business outcome]
  S --> R
  F --> R
```
Battlecard: “Fabric already licensed” → quantify marginal capacity, concurrency, skills and actual cost; “Snowflake handles everything” → benchmark required pipeline and AI needs; “Databricks always cheaper” → reject universal claim, measure comparable work. Use existing incumbent as viable baseline.

Scorecard: mandatory gates first, then rate 1–5 with evidence; weighted score = sum(weight × rating/5); unknowns remain blank and no final score until material evidence exists. Weights are proposed and customer-adjusted. Use PoV protocol and TCO model; no DBU/credit/CU conversion. AI-11 drafts, vendor reviewers/FinOps check, customer board decides. Reuse per workload.
- [Databricks reference architectures](https://docs.databricks.com/aws/en/lakehouse-architecture/reference) (retrieved 2026-12-24; check scope)
- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
- [Snowflake architecture](https://docs.snowflake.com/en/user-guide/intro-key-concepts) (retrieved 2026-12-24; check scope)
- [Snowflake compute cost](https://docs.snowflake.com/en/user-guide/cost-understanding-compute) (retrieved 2026-12-24; check scope)
- [Fabric overview](https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview) (retrieved 2026-12-24; check scope)
- [OneLake](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview?trk=public_post-text) (retrieved 2026-12-24; check scope)
- [FABPRICE official navigation](https://azure.microsoft.com/en-us/pricing/details/microsoft-fabric/) (verify exact page and applicability before use)
