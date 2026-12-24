# Official source notes (checked 2026-12-25)

Selected official pages used to design native starters. AWS scope unless stated; do not assume Azure/GCP parity. The sources establish documented interfaces, not executed results. Reopen applicable sections before execution; check preview, runtime, permissions and region.

- [SQL range](https://docs.databricks.com/aws/en/sql/language-manual/functions/range): bounded synthetic rows.
- [AQE](https://docs.databricks.com/aws/en/optimizations/aqe): executed plan needed, EXPLAIN does not run AQE.
- [Liquid clustering](https://docs.databricks.com/aws/en/tables/clustering) / [CLUSTER BY](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-cluster-by): syntax and OPTIMIZE.
- [MERGE INTO](https://docs.databricks.com/aws/en/sql/language-manual/delta-merge-into): deduplicate source per target key.
- [Structured Streaming tutorial](https://docs.databricks.com/aws/en/structured-streaming/tutorial), [checkpoints](https://docs.databricks.com/aws/en/structured-streaming/checkpoints): bounded AvailableNow and restart scope.
- [UC privileges](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges): inspect grants; real personas still needed.
- [Billing usage](https://docs.databricks.com/aws/en/admin/system-tables/billing), [cost queries](https://docs.databricks.com/aws/en/admin/usage/system-tables): scope usage by actual metadata, handle corrections and units.
- [AI Search query](https://docs.databricks.com/aws/en/ai-search/query-ai-search), [filtering](https://docs.databricks.com/aws/en/ai-search/filtering-guide): endpoint-specific filter syntax, application-level authorization must be designed/tested.
- [MLflow GenAI evaluation](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-harness), [datasets](https://docs.databricks.com/aws/en/mlflow3/genai/eval-monitor/concepts/eval-datasets): dataset-based evaluation; judges require human calibration.

All other claim references use the existing V3.1 register. No new regional availability, measured latency, savings, or feature status asserted.
