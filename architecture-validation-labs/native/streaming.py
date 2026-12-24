"""Manual Databricks notebook starter for L04/L10. Never executes on import.

Run in an approved disposable workspace with Spark and dbutils. Only synthetic
files and a new managed table are created. Not a full freshness or DR benchmark.
"""
import re
import json
def run(spark,dbutils,volume,table,run_id,authorization):
    if authorization!="APPROVED_SYNTHETIC_SANDBOX":
        raise ValueError("explicit sandbox authorization required")
    ident=r"[A-Za-z_][A-Za-z0-9_]*"
    if not re.fullmatch(r"/Volumes/"+ident+"/"+ident+"/"+ident,volume):
        raise ValueError("use approved UC volume root")
    if not re.fullmatch(r"[a-z0-9_]{6,32}",run_id):
        raise ValueError("unique run id required")
    if not re.fullmatch(ident+r"\."+ident+r"\.v34_"+run_id+r"_stream",table):
        raise ValueError("new table must match dedicated run id")
    if spark.catalog.tableExists(table):
        raise ValueError("target already exists")
    base=volume+"/v34_"+run_id
    if any(x.path.rstrip("/").split("/")[-1]=="v34_"+run_id for x in dbutils.fs.ls(volume)):
        raise ValueError("run path already exists")
    inp=base+"/input";cp=base+"/checkpoint"
    dbutils.fs.mkdirs(inp)
    dbutils.fs.put(inp+"/batch1.json",'{"id":"e1","value":10}\n{"id":"e2","value":20}\n',False)
    progress=[]
    def batch():
        q=(spark.readStream.schema("id STRING, value INT").json(inp)
           .writeStream.format("delta").option("checkpointLocation",cp)
           .trigger(availableNow=True).toTable(table))
        try:
            if not q.awaitTermination(120):
                raise TimeoutError("bounded batch exceeded 120 seconds")
            progress.append(q.recentProgress)
        finally:
            if q.isActive:q.stop()
        return [(r["id"],r["value"]) for r in spark.table(table).orderBy("id").collect()]
    first=batch();second=batch()
    dbutils.fs.put(inp+"/batch2.json",'{"id":"e3","value":30}\n',False)
    third=batch()
    expected=[("e1",10),("e2",20)]
    report=dict(first=first,restart=second,append=third,progress=progress,
                replay_ok=first==second==expected,append_ok=third==expected+[("e3",30)],
                notice="Component checkpoint test only; no end-to-end freshness, duplicate-event or regional DR conclusion.")
    print(json.dumps(report,default=str,indent=2))
    if not report["replay_ok"] or not report["append_ok"]:
        raise AssertionError("synthetic workspace output mismatch")
    return report
