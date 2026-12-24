-- Deterministic classification; first occurrence of each id wins in this exercise.
WITH readings AS (
  SELECT * FROM VALUES (1,'e1',4),(2,'e2',CAST(NULL AS INT)),(3,'e3',-1),(4,'e1',5),(5,'e4',100),(6,'e5',101) AS t(seq,id,value)
), ranked AS (
  SELECT *, row_number() OVER (PARTITION BY id ORDER BY seq) AS rn FROM readings
), classified AS (
  SELECT *, CASE WHEN rn>1 THEN 'duplicate' WHEN value IS NULL THEN 'null'
    WHEN value<0 OR value>100 THEN 'range' ELSE 'accepted' END AS disposition FROM ranked
)
SELECT disposition,count(*) AS n FROM classified GROUP BY disposition ORDER BY disposition;
-- Expected accepted 2, duplicate 1, null 1, range 2; sum 6.
