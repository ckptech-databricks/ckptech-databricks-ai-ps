-- Read-only inline synthetic subset. No actual source connection or native execution here.
-- Review in authorized sandbox; this does not test identity, workload performance or production semantics.
WITH q AS (SELECT * FROM VALUES ('e1','line1',20),('e1','line1',20),('e3','line2',40) AS v(id,asset,temperature)), dedup AS (SELECT DISTINCT * FROM q) SELECT asset,count(*) AS samples,avg(temperature) AS mean_temp FROM dedup GROUP BY asset ORDER BY asset;
