"""V3.5 illustrative workload economics. No cloud calls or pricing lookup."""
import argparse
from decimal import Decimal, ROUND_CEILING
import hashlib
import json
import math
from pathlib import Path
import sys
from datetime import datetime, timezone
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
NAMES={"Databricks":"DBU","Snowflake":"credit","Fabric":"CU-hour"}
NUMBERS=("meter_per_bundle","meter_rate","separate_infra_per_bundle","storage_network_monthly",
         "support_licenses_monthly","operations_monthly","throughput","selected_units","hours_month",
         "utilization","peak_units","labor_days","labor_rate","tooling","dual_run_months",
         "dual_run_incremental","contingency","annual_benefit")
def load(p):return json.loads(p.read_text(encoding="utf-8"))
def dec(v):
    if type(v) not in (int,float) or not math.isfinite(v):
        raise ValueError("finite numeric input required")
    return Decimal(str(v))
def require(condition,message):
    if not condition:raise ValueError(message)
def nonnegative(v):
    v=dec(v);require(v>=0,"negative input");return v
def ceil(v):return int(v.to_integral_value(rounding=ROUND_CEILING))
def validate(a):
    require(a["mode"]=="ILLUSTRATIVE","this model does not accept verified-quote status")
    require(a["currency"]=="USD","normalize all inputs to USD first")
    require(isinstance(a["workload"],str) and a["workload"].strip(),"workload definition required")
    for k in ("monthly_bundles","annual_growth","annual_escalation","discount_rate","baseline_variable","baseline_fixed"):
        nonnegative(a[k])
    require(a["monthly_bundles"]>0,"positive volume required")
    for k in ("demand_multipliers","rate_multipliers"):
        x=a[k]
        require(isinstance(x,list) and len(x)==3,"three sensitivity multipliers")
        lo,mid,hi=map(dec,x)
        require(0<lo<=1==mid<=hi,"low/base/high multipliers required")
    require(len(a["platforms"])==3 and {p["name"] for p in a["platforms"]}==set(NAMES),"exactly three candidate platforms")
    for p in a["platforms"]:
        require(p["meter"]==NAMES[p["name"]],"incorrect meter; never convert credits, DBUs or CUs")
        for k in NUMBERS:nonnegative(p[k])
        require(p["meter_per_bundle"]>0,"positive benchmark meter intensity required")
        require((p["throughput"]==0 if p["name"]=="Fabric" else p["throughput"]>0),"invalid throughput")
        require(0<p["utilization"]<=1 and 0<p["hours_month"]<=744,"invalid headroom or hours")
        for k in ("selected_units","peak_units"):
            require(p[k]>0 and int(p[k])==p[k],"resource units must be positive integers")
        require(p["dual_run_months"]<=36,"dual run outside horizon")
    return a
def annual(a,p,year,demand_multiplier=1,rate_multiplier=1):
    y=year-1
    demand=dec(a["monthly_bundles"])*dec(demand_multiplier)*(1+dec(a["annual_growth"]))**y
    meter_intensity=dec(p["meter_per_bundle"])
    capacity=dec(p["selected_units"])
    hours=dec(p["hours_month"]); util=dec(p["utilization"])
    fabric=p["name"]=="Fabric"
    resource_hours=demand*meter_intensity if fabric else demand/dec(p["throughput"])
    peak=dec(p["peak_units"])*dec(demand_multiplier)*(1+dec(a["annual_growth"]))**y
    required=max(ceil(resource_hours/(hours*util)),ceil(peak))
    fit=required<=capacity
    quantity=capacity*hours if fabric else demand*meter_intensity
    escalation=12*(1+dec(a["annual_escalation"]))**y
    meter_cost=quantity*dec(p["meter_rate"])*dec(rate_multiplier)*escalation
    infra=demand*dec(p["separate_infra_per_bundle"])*escalation
    storage=dec(p["storage_network_monthly"])*escalation
    support=dec(p["support_licenses_monthly"])*escalation
    ops=dec(p["operations_monthly"])*escalation
    total=meter_cost+infra+storage+support+ops
    baseline=(demand*dec(a["baseline_variable"])+dec(a["baseline_fixed"]))*escalation
    return dict(year=year,bundles_month=demand,work_resource_hours_month=resource_hours,
                required_units=required,selected_units=int(capacity),fit_screen="FIT SCREEN" if fit else "BLOCKED",
                meter=p["meter"],metered_quantity_month=quantity,meter_cost_year=meter_cost,
                infra_year=infra,storage_network_year=storage,support_licenses_year=support,operations_year=ops,
                run_cost=total,baseline_run_cost=baseline,net_cashflow=baseline-total+dec(p["annual_benefit"]),
                cost_per_success=total/(12*demand))
def transition(p):
    return (dec(p["labor_days"])*dec(p["labor_rate"])+dec(p["tooling"])+dec(p["dual_run_months"])*dec(p["dual_run_incremental"]))*(1+dec(p["contingency"]))
def platform(a,p,demand_multiplier=1,rate_multiplier=1):
    rows=[annual(a,p,y,demand_multiplier,rate_multiplier) for y in (1,2,3)]
    move=transition(p);cash=[r["net_cashflow"] for r in rows]
    tco=move+sum(r["run_cost"] for r in rows)
    npv=-move+sum(c/(1+dec(a["discount_rate"]))**y for y,c in enumerate(cash,1))
    cumulative=-move;payback=0 if cumulative>=0 else None
    for y,c in enumerate(cash,1):
        cumulative+=c
        if payback is None and cumulative>=0:payback=y
    return dict(platform=p["name"],years=rows,transition_cost=move,tco_36m=tco,npv=npv,
                transition_roi=(sum(cash)-move)/move if move>0 else None,first_break_even_year=payback,
                fit_screen="FIT SCREEN" if all(r["fit_screen"]=="FIT SCREEN" for r in rows) else "BLOCKED",
                decision_status="ILLUSTRATIVE_ONLY")
def calculate(a):
    validate(a)
    base=[platform(a,p) for p in a["platforms"]]
    sensitivity=[]
    for p in a["platforms"]:
        for d in a["demand_multipliers"]:
            for rate in a["rate_multipliers"]:
                x=platform(a,p,d,rate)
                sensitivity.append(dict(platform=p["name"],demand_multiplier=d,meter_rate_multiplier=rate,
                                        tco_36m=x["tco_36m"],required_units_y3=x["years"][-1]["required_units"],
                                        selected_units=x["years"][-1]["selected_units"],fit_screen=x["fit_screen"]))
    return dict(mode="ILLUSTRATIVE",currency=a["currency"],workload=a["workload"],decision_status="BLOCKED_FOR_CUSTOMER_COMMITMENT",
                notice="Hypothetical input arithmetic; no vendor price, observed benchmark, quote, approval or recommendation.",
                platforms=base,sensitivity=sensitivity)
def serial(o):
    if isinstance(o,Decimal):return float(o)
    raise TypeError(type(o).__name__)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,default=HERE/"examples/illustrative-assumptions.json")
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    try:
        input_path=args.input.expanduser().resolve()
        if input_path.is_relative_to(ROOT) and input_path!=HERE/"examples/illustrative-assumptions.json":
            raise ValueError("use private input outside repository")
        a=load(input_path);result=calculate(a)
        result["input_sha256"]=hashlib.sha256(input_path.read_bytes()).hexdigest()
        result["calculator_sha256"]=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        result["recorded_at"]=datetime.now(timezone.utc).isoformat()
        output=json.dumps(result,default=serial,indent=2,allow_nan=False)+"\n"
        if args.out:
            out=args.out.expanduser().resolve()
            if out.is_relative_to(ROOT):raise ValueError("private output required outside repo")
            with out.open("x",encoding="utf-8") as f:f.write(output)
        else:print(output,end="")
        return 0
    except (ValueError,KeyError,TypeError,OSError,ArithmeticError) as ex:
        print("BLOCKED:",str(ex),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
