-- Read-only inline synthetic subset. No actual source connection or native execution here.
-- Review in authorized sandbox; this does not test identity, workload performance or production semantics.
WITH e AS (SELECT * FROM VALUES ('e1','facility-A','completed'),('e1','facility-A','completed'),('e2','facility-A','completed'),('e3','facility-B','cancelled') AS v(id,facility,status)), dedup AS (SELECT DISTINCT * FROM e) SELECT facility,count(*) AS completed FROM dedup WHERE status='completed' GROUP BY facility ORDER BY facility;
