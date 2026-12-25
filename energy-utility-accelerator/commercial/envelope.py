"""Synthetic telemetry volume planning only; not DBU/SKU sizing or prices."""
import argparse
from decimal import Decimal
import json
import math
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
def calc(a):
    if a["mode"]!="ILLUSTRATIVE":raise ValueError("illustrative only")
    keys=("devices","interval_seconds","payload_bytes","peak_multiplier","retention_days","compression_ratio","replica_factor","overhead_multiplier")
    d={}
    for k in keys:
        x=a[k]
        if type(x) not in (int,float) or not math.isfinite(x) or x<=0:raise ValueError("positive finite "+k)
        d[k]=Decimal(str(x))
    for k in ("devices","payload_bytes","retention_days","replica_factor"):
        if d[k]!=int(d[k]):raise ValueError("integer "+k)
    if d["peak_multiplier"]<1 or d["compression_ratio"]>1 or d["overhead_multiplier"]<1:raise ValueError("invalid multipliers")
    rate=d["devices"]/d["interval_seconds"];daily=rate*86400
    raw=daily*d["payload_bytes"];store=raw*d["retention_days"]*d["compression_ratio"]*d["replica_factor"]*d["overhead_multiplier"]
    return {"mode":"ILLUSTRATIVE","average_events_per_second":float(rate),"peak_events_per_second":float(rate*d["peak_multiplier"]),"daily_events":float(daily),"raw_gb_per_day_decimal":float(raw/10**9),"retained_tb_decimal":float(store/10**12),"notice":"Input-driven payload volume, not throughput benchmark, actual storage, capacity or vendor cost. Separate queues, indexes, versions, checkpoints, logs and AI workloads."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--input",type=Path,default=HERE/"illustrative-input.json");a=p.parse_args()
    try:print(json.dumps(calc(json.loads(a.input.read_text())),indent=2,allow_nan=False));return 0
    except (ValueError,KeyError,TypeError,OSError,ArithmeticError) as e:print("BLOCKED:",str(e),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
