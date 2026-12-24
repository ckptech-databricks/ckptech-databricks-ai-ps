# Feature decision matrix

All customer applicability unverified. See source register for exact sections and dates.

| Claim | Capability | Decision | Scope and proof needed |
|---|---|---|---|
| C01 | Accounts, workspaces and regional metastores organize AWS deployments; control and compute planes have distinct roles. | Choose workspace isolation and governance boundaries. | Region, identity, ownership, residency. Draw planes and storage boundaries; verify cross-workspace access. |
| C02 | The architecture framework has seven pillars including governance and interoperability. | Use pillars for ADR review. | SLOs, privacy, operations. Owner review per pillar. |
| C03 | Medallion is a documented lakehouse pattern. | Choose layers based on quality and reuse rather than mandate. | Replay, retention, consumers. Reconciliation and failure recovery. |
| C04 | AWS examples include S3, Kinesis and DMS; Azure uses ADLS Gen2, Event Hubs and Data Factory; GCP uses Cloud Storage, Pub/Sub and Datastream. | Map cloud-native services; do not infer parity. | Region, contracts, network. Test actual connectors and permissions. |
| C05 | AWS feature availability differs by region; designated services use separate geography rules. | Check feature support and residency separately. | Region, tier, feature, processing geography. Record applicable table row and residency terms. |
| C06 | Azure architecture guidance covers platform planes and lakehouse concepts. | Use cloud-specific docs for Azure decisions. | Tenant, subscription, region, identity. Verify exact Azure feature/deployment sections. |
| C07 | AWS compute overview distinguishes serverless, classic and SQL warehouses. | Classify workload; compare operational control and economics. | Concurrency, SLA, libraries, network. Benchmark equal workloads. |
| C08 | AWS serverless notebooks/jobs support Spark Connect rather than RDD APIs; R is unsupported. | Check code compatibility before serverless migration. | RDDs, R, UDFs, dependencies, storage. Run compatibility and output parity tests. |
| C09 | SQL warehouses have serverless and classic options. | Evaluate BI-specific compute. | Query mix, concurrency, startup SLA. Collect p95 and cost at equal workload. |
| C10 | Unity Catalog uses catalog/schema/object namespace; managed tables and volumes include storage lifecycle management, unlike external assets. | Choose ownership and storage lifecycle. | Groups, ownership, locations, retention. Test allow/deny including direct storage paths. |
| C11 | AWS networking distinguishes user ingress, control-to-classic compute and serverless-to-resource paths. | Secure each path independently. | DNS, routes, egress, firewall. Test allowed and denied traffic. |
| C12 | Unity Catalog documentation covers access control, lineage and auditing. | Design governance operating model. | Audit retention, lineage coverage, external access. Verify real audit events and exceptions. |
| C13 | Liquid clustering is a layout alternative to partitioning and ZORDER; AWS docs identify GA for Delta from DBR 15.4 LTS. | Compare layout choices under changing queries. | Runtime, protocol, clients, filters. Benchmark scan/write/maintenance with equal results. |
| C14 | Delta MERGE supports insert, update and delete. | Specify keys, replay and late updates. | Uniqueness, ordering, deletes, evolution. Replay duplicates and reconcile target. |
| C15 | AQE can change join strategy, consolidate shuffle partitions and handle skew at runtime. | Require diagnostics before resizing. | Plan, skew, spill, task distribution. Compare executed plans and stage metrics. |
| C16 | Lakeflow pipelines use Spark Declarative Pipelines and add CDC, expectations and event logging. | Compare declarative and existing orchestration. | CDC semantics, checkpoints, schema drift. Test restart, replay and late events. |
| C17 | AWS and GCP reference guides distinguish ingestion from federation and query pushdown. | Consider coexistence before copying data. | Source load, network, access, egress. Measure source impact and parity. |
| C18 | Reference architectures span sources through consumption; they do not establish a cutover SLA. | Plan pilot, dual run, rollback. | Dependencies, downtime, reconciliation. Acceptance and rollback rehearsal. |
| C19 | AWS describes Agent Bricks as a developer platform for custom agent deployment and operation. | Compare coded agents with simpler workflows. | Model, tool permissions, isolation, region. Test authorization, failure handling, traces. |
| C20 | AI Search supports vector and hybrid retrieval; reviewed page labels full-text keyword search and retrieval quality evaluation Beta. | Start with baseline retrieval; do not assume GraphRAG is necessary or a managed feature. | ACLs, corpus, refresh, query types. Compare baseline vs graph retrieval; denial tests. |
| C21 | MLflow GenAI evaluation uses datasets and scorers to compare versions. | Define evaluation gates before model selection. | Ground truth, safety, cost, latency. Version dataset, scores and failures; human calibration. |
| C22 | AWS system.billing.usage provides account usage records with documented access and delivery timing. | Combine usage with commercial and cloud charges. | SKU, unit, attribution, corrections, contract. Reconcile invoice and workload outputs. |
| C23 | Databricks publishes pay-as-you-go and committed-use pricing approaches. | Request scoped quote; list price is not effective price. | Cloud, region, SKU, storage, network, currency. Equal-workload comparisons with signed inputs. |
| C24 | Runtime, platform and product release notes are published separately. | Recheck support and release maturity. | Runtime, SKU, region, preview terms. Record exact release section and support terms. |
| C25 | AWS serverless limitations and regional support are separately documented. | Treat unknown availability as blocking. | Cloud, region, tier, runtime, feature. Applicable documentation and tests. |
