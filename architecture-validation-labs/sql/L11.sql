-- Read-only billing owner query. Intentionally empty by default; replace all three
-- sentinel values only after approved workspace/job scope and dates are known.
-- Dates are exclusive end; limit interval and validate usage arrival/corrections.
SELECT sku_name, usage_unit, record_type, sum(usage_quantity) AS quantity
FROM system.billing.usage
WHERE workspace_id = '__APPROVED_WORKSPACE_ID__'
  AND usage_metadata.job_id = '__APPROVED_JOB_ID__'
  AND usage_date >= DATE '2000-01-01' AND usage_date < DATE '2000-01-01'
GROUP BY sku_name, usage_unit, record_type
ORDER BY sku_name, usage_unit, record_type;
-- Preserve signed correction records and applicable rates; no list-price claim.
