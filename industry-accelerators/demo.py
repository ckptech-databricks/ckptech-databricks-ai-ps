"""Shared six-sector synthetic demo; no Databricks, model or network calls."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta, datetime, timezone
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def load(p):return json.loads(p.read_text(encoding="utf-8"))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def utc(x):
    d=datetime.fromisoformat(x)
    require(d.tzinfo is not None and d.utcoffset().total_seconds()==0,"UTC required")
    return d
def integer(x):
    require(type(x) is int,"integer required")
    return x
def dedup(rows):
    seen={}
    for row in rows:
        key=row[0]
        require(key not in seen or seen[key]==row,"conflicting ID "+key)
        seen[key]=row
    return list(seen.values())
def utility():
    spec=importlib.util.spec_from_file_location("utility_reference_v39",ROOT/"energy-utility-accelerator/demo.py")
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def banking(d):
    latest={};seen={};cutoff=utc(d["cutoff"])
    for row in d["revisions"]:
        k,rev,ts,entity,currency,amount,status=row
        if utc(ts)>cutoff:continue
        require(integer(rev)>0 and status in ("active","cancelled"),"invalid revision")
        integer(amount)
        require((k,rev) not in seen or seen[k,rev]==row,"conflicting revision")
        seen[k,rev]=row
        if k not in latest or rev>latest[k][1]:latest[k]=row
    totals=defaultdict(int)
    for _,_,_,entity,currency,amount,status in latest.values():
        if status=="active":totals[entity+"/"+currency]+=amount
    controls=d["controls"]
    for v in controls.values():integer(v)
    keys=set(totals)|set(controls)
    difference={k:totals.get(k,0)-controls.get(k,0) for k in sorted(keys)}
    missing=sorted(set(totals)^set(controls))
    threshold=integer(d["triage_threshold_minor"]);require(threshold>0,"positive threshold")
    alerts=sorted(x["case"] for x in d["triage"] if integer(x["amount_minor"])>=threshold and x["review"]=="pending")
    return dict(totals_minor=dict(totals),difference_minor=difference,missing_control_keys=missing,reconciled=not any(difference.values()) and not missing,triage_for_human_review=alerts,notice="Not fraud detection accuracy or regulatory risk calculation.")
def insurance(d):
    rows=dedup(d["claims"]);counts=Counter();unknown=[]
    for k,line,status in rows:
        mapped=d["dictionary"].get(line+"/"+status)
        if mapped is None:unknown.append(k)
        else:counts[line+"/"+mapped]+=1
    results={}
    for q in d["queries"]:
        when=date.fromisoformat(q["loss_date"]);candidates=[]
        for p in d["policies"]:
            start,end=date.fromisoformat(p["from"]),date.fromisoformat(p["to"])
            require(start<end,"invalid policy interval")
            if p["id"]==q["policy"] and start<=when<end:candidates.append(p)
        # Fail closed for overlapping versions, missing role or missing date.
        results[q["id"]]=candidates[0]["version"] if len(candidates)==1 and q["role"] in candidates[0]["roles"] else None
    return dict(counts=dict(counts),quarantined_claims=sorted(unknown),unclassified=len(rows)-sum(counts.values())-len(unknown),policy_versions=results,notice="Version selection only; no claim adjudication or LLM.")
def manufacturing(d):
    u=utility()
    return dict(quality=u.telemetry(d),maintenance=u.maintenance(d),notice="Reused V3.7 reference algorithms; no equipment measurements or actual model performance.")
def retail(d):
    net=defaultdict(int)
    for _,day,units in dedup(d["sales"]):
        date.fromisoformat(day);net[day]+=integer(units)
    availability={}
    for day,flag in d["days"]:
        date.fromisoformat(day);require(type(flag) is bool and day not in availability,"invalid availability")
        availability[day]=flag
    require(set(net)<=set(availability),"sales day lacks stock status")
    cutoff=date.fromisoformat(d["cutoff"]);errors=[];skipped=[];evaluations=[]
    for day,flag in sorted(availability.items()):
        dt=date.fromisoformat(day)
        if dt<=cutoff:continue
        prior=(dt-timedelta(days=7)).isoformat()
        # Frozen training cutoff. Missing/stockout observations never imputed zero.
        if not flag or not availability.get(prior) or date.fromisoformat(prior)>cutoff or day not in net or prior not in net:
            skipped.append(day);continue
        actual,pred=net[day],net[prior]
        require(actual>=0 and pred>=0,"net demand negative; review returns")
        errors.append((abs(actual-pred),actual));evaluations.append(dict(day=day,actual=actual,baseline=pred))
    denominator=sum(x[1] for x in errors)
    return dict(net_units=dict(net),evaluated=evaluations,skipped=skipped,wape=float(Fraction(sum(x[0] for x in errors),denominator)) if denominator else None,notice="Frozen one-week baseline on observable synthetic days, not a forecast model or revenue estimate.")
def healthcare(d):
    counts=Counter()
    for _,facility,day,status in dedup(d["encounters"]):
        date.fromisoformat(day);require(status in ("completed","cancelled"),"unknown status")
        if status=="completed":counts[facility+"/"+day]+=1
    u=utility()
    results={q["id"]:u.lexical(d,q["role"],q["query"]) for q in d["queries"]}
    return dict(completed_encounters=dict(counts),retrieved_ids=results,notice="Synthetic role-filtered retrieval logic only, not actual identity enforcement or clinical guidance.")
def telecommunications(d):
    rows=dedup(d["events"]);disp=Counter(duplicate=len(d["events"])-len(rows));tot=defaultdict(lambda:[0,0])
    for _,cell,event,arrival,n,den in rows:
        lag=(utc(arrival)-utc(event)).total_seconds()
        if integer(den)<=0 or integer(n)<0 or n>den or lag<0:disp["invalid"]+=1;continue
        if lag>600:disp["late"]+=1;continue
        disp["accepted"]+=1;tot[cell][0]+=n;tot[cell][1]+=den
    services={}
    for region,count in d["service_counts"]:
        require(region not in services and integer(count)>=0,"invalid region count")
        services[region]=count
    return dict(dispositions=dict(disp),unclassified=len(d["events"])-sum(disp.values()),weighted_ratio={k:float(Fraction(n,den)) for k,(n,den) in tot.items()},service_counts=services,notice="Illustrative ratio; missing-window coverage and release-specific counter semantics require separate tests.")
METHODS={"BANK":banking,"INS":insurance,"MFG":manufacturing,"RET":retail,"HEALTH":healthcare,"TEL":telecommunications}
def check():
    c=load(HERE/"catalog.json");src=load(HERE/"sources.json")
    claims={x["id"] for x in load(ROOT/"knowledge-base/claims.json")}
    labs={x["id"] for x in load(ROOT/"architecture-validation-labs/catalog.json")}
    comp={x["id"] for x in load(ROOT/"competency-assessment/catalog.json")}
    routes=load(ROOT/"knowledge-base/routing.json")
    require(len(c)==6 and {x["id"] for x in c}==set(METHODS),"catalog coverage")
    require(len(src)==11 and len({x["id"] for x in src})==11,"source count")
    for x in c:
        require(set(x["claims"])<=claims and set(x["labs"])<=labs and set(x["competencies"])<=comp,"invalid reference")
        require(set(x["skills"])<=set(routes["skills"]) and set(x["agents"])<=set(routes["agents"]),"invalid route")
        require(set(x["sources"])<={s["id"] for s in src},"unknown source")
        require((ROOT/"docs/19-customer-simulations"/(x["original"]+".md")).is_file(),"original case missing")
        for f in ("README.md","fixture.json","starter.sql"):
            require((HERE/"sectors"/x["slug"]/f).is_file(),"missing deliverable")
        require((ROOT/"images"/("industry-"+x["slug"]+"-architecture.svg")).is_file(),"missing diagram")
    return c
def run(which,out):
    c=check();require(which=="all" or which in METHODS,"unknown sector")
    out=Path(out).expanduser().resolve();require(not out.is_relative_to(ROOT),"private output outside repo")
    out.mkdir(mode=0o700,parents=False,exist_ok=False)
    results=[]
    for x in c:
        k=x["id"]
        if which!="all" and which!=k:continue
        f=HERE/"sectors"/x["slug"]/"fixture.json"
        p=out/(k+".json")
        result=METHODS[k](load(f))
        p.write_text(json.dumps(dict(mode="SYNTHETIC_OFFLINE",sector=k,result=result),indent=2,allow_nan=False)+"\n")
        results.append(dict(sector=k,file=p.name,sha256=sha(p),fixture_sha256=sha(f)))
    m=dict(status="SYNTHETIC_EXECUTED",mode="SYNTHETIC_OFFLINE",results=results,code_sha256=sha(Path(__file__)),utility_reference_sha256=sha(ROOT/"energy-utility-accelerator/demo.py"),live_calls=0,approval=False)
    (out/"manifest.json").write_text(json.dumps(m,indent=2)+"\n");print(json.dumps(m,indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="cmd",required=True)
    s.add_parser("check")
    a=s.add_parser("run");a.add_argument("sector");a.add_argument("--out",required=True)
    a=s.add_parser("plan");a.add_argument("sector")
    a=p.parse_args()
    try:
        if a.cmd=="check":print(f"Industry accelerator checks passed: {len(check())} sectors, 11 sources; no cloud calls.")
        elif a.cmd=="run":run(a.sector,a.out)
        else:print(json.dumps(dict(next(x for x in check() if x["id"]==a.sector),status="PLAN_ONLY"),indent=2))
        return 0
    except (OSError,ValueError,TypeError,KeyError,StopIteration,ArithmeticError) as e:
        print("BLOCKED:",str(e),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
