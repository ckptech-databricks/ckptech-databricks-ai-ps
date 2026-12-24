-- Synthetic skewed key distribution; not a representative benchmark.
-- Run with reviewed alternative configurations, not by changing production settings.
WITH events AS (
  SELECT id, CASE WHEN id < 9000 THEN 0 ELSE pmod(id,100) END AS k
  FROM range(10000)
), dim AS (SELECT id AS k, id * 2 AS v FROM range(100))
SELECT e.k, count(*) AS n, sum(d.v) AS total
FROM events e JOIN dim d ON e.k = d.k GROUP BY e.k ORDER BY e.k;
-- Inspect actual executed profile and task metrics. Small dimension may be broadcast.
-- For a skew-shuffle experiment specialist must verify physical plan and adjust safely.
