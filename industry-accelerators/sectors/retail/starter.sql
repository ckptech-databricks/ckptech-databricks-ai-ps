-- Read-only inline synthetic subset. No actual source connection or native execution here.
-- Review in authorized sandbox; this does not test identity, workload performance or production semantics.
WITH s AS (SELECT * FROM VALUES ('s1','2026-01-01',10),('s1','2026-01-01',10),('s2','2026-01-01',-2),('s3','2026-01-02',12) AS v(id,day,units)), dedup AS (SELECT DISTINCT * FROM s) SELECT day,sum(units) AS net_units FROM dedup GROUP BY day ORDER BY day;
