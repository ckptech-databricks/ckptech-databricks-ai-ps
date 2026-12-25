-- Inline read-only synthetic latest revision, not a settlement engine.
WITH revisions AS (SELECT * FROM VALUES ('t1',1,10,50,'USD','active'),('t1',3,12,50,'USD','active'),('t1',2,11,50,'USD','active'),('t2',1,3,20,'EUR','active'),('t3',1,5,-10,'USD','active'),('t3',2,5,-10,'USD','cancelled') AS t(trade_id,rev,mwh,price,currency,status)),
ranked AS (SELECT *,row_number() OVER(PARTITION BY trade_id ORDER BY rev DESC) AS rn FROM revisions)
SELECT currency,sum(CAST(mwh AS DECIMAL(18,4))*CAST(price AS DECIMAL(18,4))) AS signed_notional FROM ranked WHERE rn=1 AND status='active' GROUP BY currency ORDER BY currency;
-- Expected EUR 60, USD 600; actual as-of cutoff, revision conflicts and fees require specialist work.
