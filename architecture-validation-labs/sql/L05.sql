-- Retain tombstones (NULL value) with sequence to avoid resurrection from late changes.
-- This exercise uses unique sequence per key. Conflicting same-sequence source is a blocker.
CREATE TABLE {{P}}_cdc (k STRING, seq INT, val INT) USING DELTA;
MERGE INTO {{P}}_cdc AS t
USING (
  SELECT k, seq, val FROM (
    SELECT k,seq,val,row_number() OVER (PARTITION BY k ORDER BY seq DESC) AS rn
    FROM VALUES ('a',1,20),('a',3,30),('a',2,25),('b',1,40),('b',2,CAST(NULL AS INT)),('c',1,50) AS v(k,seq,val)
  ) WHERE rn=1
) AS s ON t.k=s.k
WHEN MATCHED AND s.seq>t.seq THEN UPDATE SET t.seq=s.seq,t.val=s.val
WHEN NOT MATCHED THEN INSERT (k,seq,val) VALUES (s.k,s.seq,s.val);
SELECT k,seq,val FROM {{P}}_cdc ORDER BY k;
MERGE INTO {{P}}_cdc AS t
USING (
  SELECT k, seq, val FROM (
    SELECT k,seq,val,row_number() OVER (PARTITION BY k ORDER BY seq DESC) AS rn
    FROM VALUES ('a',1,20),('a',3,30),('a',2,25),('b',1,40),('b',2,CAST(NULL AS INT)),('c',1,50) AS v(k,seq,val)
  ) WHERE rn=1
) AS s ON t.k=s.k
WHEN MATCHED AND s.seq>t.seq THEN UPDATE SET t.seq=s.seq,t.val=s.val
WHEN NOT MATCHED THEN INSERT (k,seq,val) VALUES (s.k,s.seq,s.val);
SELECT k,seq,val FROM {{P}}_cdc ORDER BY k;
SELECT k,val FROM {{P}}_cdc WHERE val IS NOT NULL ORDER BY k;
SELECT count(*)-count(DISTINCT k) AS duplicate_keys FROM {{P}}_cdc;
-- Expected active a=30,c=50, tombstone b seq=2; compare both full snapshots.
