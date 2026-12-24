# Enterprise AI architecture and evaluation
Purpose: choose the simplest governed solution. Audience: AI lead, CISO, SA. Input: approved corpus, access model, query classes, quality and latency targets.

Baseline: retrieval of authorized document chunks, model generation with source citations, abstention and human feedback. GraphRAG adds entity/relationship extraction, provenance and graph traversal when questions require multi-hop reasoning (e.g. equipment → feeder → maintenance bulletin). A graph is not assumed to be a native Databricks feature or mandatory; evaluate supported graph engine/service and integration, access controls and upkeep. MLflow supports tracking/evaluation; check exact agent and search availability on chosen cloud. Agents need narrowly scoped tools, confirmation for consequential actions and trace controls; no OT control or autonomous trading.

| Evaluation | Method |
|---|---|
| Grounding | curated questions with expected source and answer; human SME review |
| Retrieval | recall@k against labeled relevant docs; compare keyword/vector/graph |
| Security | deny forbidden document, prompt injection, cross-persona cache tests |
| Reliability | stale index, timeout, tool failure, abstention |
| Economics | p95 latency, cost per correct authorized answer, indexing cost |

AI-07 drafts architecture and tests; AI-12 attacks assumptions. Use fictional docs only. Benchmark same queries and access personas; approve graph only if measurable added value outweighs complexity. Completion: signed criteria and test results; no deployment claimed. Reuse by corpus and policy.
- [MLflow](https://docs.databricks.com/aws/en/mlflow) (retrieved 2026-12-24; check scope)
- [Agent capabilities](https://docs.databricks.com/aws/en/agents/concepts) (retrieved 2026-12-24; check scope)
- [Agent evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness) (retrieved 2026-12-24; check scope)
- [ML official navigation](https://mlflow.org/docs/latest/) (verify exact page and applicability before use)
