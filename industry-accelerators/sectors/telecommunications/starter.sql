-- Read-only inline synthetic subset. No actual source connection or native execution here.
-- Review in authorized sandbox; this does not test identity, workload performance or production semantics.
WITH e AS (SELECT * FROM VALUES ('n1','cell-A',9,10),('n1','cell-A',9,10),('n2','cell-A',50,100),('n4','cell-B',0,0) AS v(id,cell,numerator,denominator)), dedup AS (SELECT DISTINCT * FROM e) SELECT cell,sum(numerator) AS n,sum(denominator) AS d,sum(numerator)*1.0/sum(denominator) AS ratio FROM dedup WHERE denominator>0 GROUP BY cell ORDER BY cell;
