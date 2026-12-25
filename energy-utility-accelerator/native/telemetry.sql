-- Read-only inline synthetic Databricks SQL starter; no workspace writes.
WITH events AS (SELECT * FROM VALUES ('a','pump',10),('b','meter',20),('a','pump',10),('c','pump',15) AS t(event_id,asset_id,kw)),
dedup AS (SELECT DISTINCT event_id,asset_id,kw FROM events),
valid AS (SELECT event_id FROM dedup GROUP BY event_id HAVING count(*)=1)
SELECT asset_id,count(*) AS samples,avg(kw) AS avg_kw FROM dedup JOIN valid USING(event_id) GROUP BY asset_id ORDER BY asset_id;
-- Expected meter 1 sample, pump 2. Not streaming, energy integration or live benchmark.
