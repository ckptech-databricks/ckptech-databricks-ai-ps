-- Approved synthetic sandbox only. Run the SAME query on each candidate compute.
-- Record output, runtime/warehouse, warm/cold status, concurrency and metering separately.
SELECT pmod(id, 16) AS bucket, count(*) AS n, sum(id) AS total
FROM range(10000) GROUP BY pmod(id,16) ORDER BY bucket;
