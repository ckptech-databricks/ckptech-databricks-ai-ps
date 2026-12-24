-- Repeat on approved warehouse configurations with equal workload and concurrency.
WITH rows AS (
 SELECT pmod(id,20) AS region_id, pmod(id,50) AS amount FROM range(100000)
)
SELECT region_id,count(*) AS n,sum(amount) AS amount FROM rows
GROUP BY region_id ORDER BY region_id;
-- Collect full result parity, query history, errors, cold/warm timing and usage.
