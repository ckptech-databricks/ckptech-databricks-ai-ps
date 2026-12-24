# enterprise ai

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C19

**Documented:** AWS describes Agent Bricks as a developer platform for custom agent deployment and operation. [S16](https://docs.databricks.com/aws/en/agents/concepts)

**Decision:** Compare coded agents with simpler workflows.

**Discovery:** Model, tool permissions, isolation, region.

**Evidence required:** Test authorization, failure handling, traces.

Customer applicability and independent validation: unverified.

## C20

**Documented:** AI Search supports vector and hybrid retrieval; reviewed page labels full-text keyword search and retrieval quality evaluation Beta. [S17](https://docs.databricks.com/aws/en/ai-search/ai-search)

**Decision:** Start with baseline retrieval; do not assume GraphRAG is necessary or a managed feature.

**Discovery:** ACLs, corpus, refresh, query types.

**Evidence required:** Compare baseline vs graph retrieval; denial tests.

Customer applicability and independent validation: unverified.

## C21

**Documented:** MLflow GenAI evaluation uses datasets and scorers to compare versions. [S18](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness)

**Decision:** Define evaluation gates before model selection.

**Discovery:** Ground truth, safety, cost, latency.

**Evidence required:** Version dataset, scores and failures; human calibration.

Customer applicability and independent validation: unverified.
