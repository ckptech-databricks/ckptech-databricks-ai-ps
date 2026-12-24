-- Only in a pre-approved disposable schema. Unique prefix; never reuse a failed run.
-- These two CREATE statements intentionally fail if tables already exist.
CREATE TABLE {{P}}_plain USING DELTA AS
SELECT id, pmod(id,100) AS meter, pmod(id,365) AS day_no, id*2 AS reading FROM range(100000);
CREATE TABLE {{P}}_clustered USING DELTA CLUSTER BY (meter, day_no) AS
SELECT id, pmod(id,100) AS meter, pmod(id,365) AS day_no, id*2 AS reading FROM range(100000);
OPTIMIZE {{P}}_clustered;
SELECT count(*) AS mismatch_count FROM (
  (SELECT * FROM {{P}}_plain EXCEPT ALL SELECT * FROM {{P}}_clustered)
  UNION ALL
  (SELECT * FROM {{P}}_clustered EXCEPT ALL SELECT * FROM {{P}}_plain)
);
SELECT count(*) AS n, sum(reading) AS total FROM {{P}}_plain WHERE meter=42 AND day_no BETWEEN 10 AND 30;
SELECT count(*) AS n, sum(reading) AS total FROM {{P}}_clustered WHERE meter=42 AND day_no BETWEEN 10 AND 30;
-- Capture query profiles and maintenance costs. Reviewer owns exact-table cleanup.
