# Workbench V3.4 — AI-assisted architecture validation labs

Fifteen decision-focused experiments. Lead architect owns the hypothesis and interpretation; AI drafts test design; specialists execute approved workloads; independent reviewers assess evidence. No live Databricks result is included.

![Validation workflow](../images/architecture-validation-lab-workflow.svg)

## Lab catalog
| Lab | Decision | Starter |
|---|---|---|
| [L01 Compute selection](labs/l01-compute-selection/README.md) | Compare serverless and classic only after workload parity. | sql/L01.sql |
| [L02 Spark diagnostics](labs/l02-spark-diagnostics/README.md) | Determine whether skew or spill warrants tuning rather than larger compute. | sql/L02.sql |
| [L03 Delta layout optimization](labs/l03-delta-layout/README.md) | Choose a layout using scan and maintenance tradeoffs. | sql/L03.sql |
| [L04 Streaming freshness and replay](labs/l04-streaming-freshness/README.md) | Evaluate microbatch freshness and duplicate/replay semantics. | native/streaming.py |
| [L05 CDC and ETRM reconciliation](labs/l05-cdc-reconciliation/README.md) | Validate latest-version upserts and idempotent replay without changing source. | sql/L05.sql |
| [L06 Unity Catalog governance](labs/l06-unity-catalog/README.md) | Evaluate managed/external ownership, discoverability and grants. | sql/L06.sql |
| [L07 Least privilege and denial](labs/l07-access-denial/README.md) | Prove authorized access and denial using distinct personas. | sql/L07.sql |
| [L08 Data quality and reconciliation](labs/l08-data-quality/README.md) | Decide quality rules and quarantine boundary. | sql/L08.sql |
| [L09 Secure network paths](labs/l09-network-boundaries/README.md) | Validate each approved ingress, compute and resource path separately. | observation only |
| [L10 Recovery and continuity](labs/l10-recovery/README.md) | Assess checkpoint restart and broader RPO/RTO separately. | native/streaming.py |
| [L11 Workload economics](labs/l11-workload-economics/README.md) | Estimate unit cost from scoped usage and approved commercial rates. | sql/L11.sql |
| [L12 SQL analytics](labs/l12-sql-analytics/README.md) | Select warehouse configuration using workload-level BI targets. | sql/L12.sql |
| [L13 Enterprise RAG](labs/l13-enterprise-rag/README.md) | Evaluate baseline retrieval and answer grounding with ACLs. | observation only |
| [L14 GraphRAG decision](labs/l14-graphrag/README.md) | Test incremental benefit of graph retrieval against the baseline. | observation only |
| [L15 AI agent evaluation](labs/l15-agent-evaluation/README.md) | Evaluate actual tool authorization, reliability and quality before adoption. | observation only |

## Run offline (Python 3.11+, no dependencies)
```bash
mkdir -p "$HOME/workbench-labs"
python3 architecture-validation-labs/runner.py check
python3 architecture-validation-labs/runner.py offline all --out "$HOME/workbench-labs/offline-01"
python3 -m unittest discover -s tests -v
```
The offline suite is deterministic with synthetic fixtures; no timings are represented as live performance. For authorized workspace tests read [native runbook](native-runbook.md), [evidence contract](evidence-contract.md), [normalized case format](case-format.md) and [source notes](source-notes.md). Use `runner.py plan L01` to print a specialist packet; `runner.py template L01` prints a blank preregistration template, and `runner.py assess L01 --plan PRIVATE_PLAN --observations PRIVATE_BUNDLE --out NEW_PRIVATE_FOLDER` checks submitted metrics/provenance only. No automatic cloud calls, setup, teardown, approvals or evidence promotion.

## Integration
- [V3.1 KB](../knowledge-base/README.md): claim IDs and exact scoped sources, reopen for actual deployment.
- [V3.2 PoV](../presales-execution/worked-utility/pov.md): [mapping](integration.md) to R1–R4 and T1–T6.
- [V3.3 harness](../evals/README-v3.3.md): AI evaluation distinct from Databricks application validation; use existing role/skill routes and handoff format; no new agent framework.
- [Evidence policy](../validation/README.md): no changes to seven final gates; labs produce proposed evidence only until real reviewer and authorized principal attest.

Public-only synthetic content; private run outputs must remain outside this repository. No real customer data, credentials, production assets or uncontrolled cloud spend.
