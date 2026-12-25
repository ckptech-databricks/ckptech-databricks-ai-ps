"""Five original synthetic demonstrations; standard library, no cloud calls."""
import argparse
from collections import defaultdict, deque
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
import math
from pathlib import Path
import re
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def load(p):return json.loads(p.read_text(encoding="utf-8"))
def write(p,o):
    p.write_text(json.dumps(o,indent=2,sort_keys=True,allow_nan=False)+"\n",encoding="utf-8")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def utc(s):
    d=datetime.fromisoformat(s)
    require(d.tzinfo is not None and d.utcoffset().total_seconds()==0,"UTC timestamp required")
    return d
def number(x):
    require(type(x) in (int,float) and math.isfinite(x),"finite numeric required")
    return x
def dec(x):
    require(isinstance(x,str),"decimal string required")
    d=Decimal(x);require(d.is_finite(),"finite decimal required");return d
def fixture():return load(HERE/"data/fixture.json")
def check():
    c=load(HERE/"catalog.json");s=load(HERE/"sources.json")
    claims={x["id"] for x in load(ROOT/"knowledge-base/claims.json")}
    labs={x["id"] for x in load(ROOT/"architecture-validation-labs/catalog.json")}
    req={x["id"] for x in load(ROOT/"examples/utility/engagement.json")["requirements"]}
    routing=load(ROOT/"knowledge-base/routing.json")
    require([x["id"] for x in c]==[f"EU{i:02}" for i in range(1,6)],"catalog ids")
    for x in c:
        require(set(x["claims"])<=claims and set(x["labs"])<=labs and set(x["req"])<=req,"invalid reference")
        require(set(x["skills"])<=set(routing["skills"]) and set(x["agents"])<=set(routing["agents"]),"invalid route")
        require((HERE/"architecture"/(x["id"].lower()+".md")).is_file(),"missing architecture")
    require(len(s)==12 and len({x["id"] for x in s})==12 and all(x["url"].startswith("https://") for x in s),"source register")
    return c
def telemetry(d):
    assets={x["id"] for x in d["assets"]}
    groups=defaultdict(list)
    for e in d["telemetry"]:groups[e["id"]].append(e)
    agg=defaultdict(lambda:{"count":0,"sum":0})
    dispositions=defaultdict(int)
    for rows in groups.values():
        e=rows[0]
        if any(x!=e for x in rows):
            dispositions["conflicting_rows"]+=len(rows);continue
        dispositions["duplicate_rows"]+=len(rows)-1
        lag=(utc(e["arrival_utc"])-utc(e["event_utc"])).total_seconds()
        if e["asset"] not in assets or e["unit"] not in ("kW","degC") or lag<0:
            dispositions["invalid"]+=1;continue
        v=number(e["value"])
        if lag>600:
            dispositions["late"]+=1;continue
        dispositions["accepted"]+=1
        key=e["asset"]+"/"+e["unit"];a=agg[key];a["count"]+=1;a["sum"]+=v
    return dict(input_rows=len(d["telemetry"]),dispositions=dict(dispositions),unclassified_rows=len(d["telemetry"])-sum(dispositions.values()),by_asset_unit=dict(agg),notice="Fixture event/arrival rule (10 minutes); sum of samples not energy integration.")
def etrm(d):
    cutoff=utc(d["trade_cutoff"]);seen={};latest={}
    for t in d["trades"]:
        if utc(t["recorded_utc"])>cutoff:continue
        require(type(t["rev"]) is int and t["rev"]>0 and t["status"] in ("active","cancelled"),"invalid trade revision")
        require(t["currency"] in ("USD","EUR"),"unsupported fixture currency")
        utc(t["interval_utc"]);dec(t["mwh"]);dec(t["price"])
        key=(t["id"],t["rev"])
        require(key not in seen or seen[key]==t,"conflicting same revision")
        seen[key]=t
        if t["id"] not in latest or t["rev"]>latest[t["id"]]["rev"]:latest[t["id"]]=t
    totals=defaultdict(Decimal)
    for t in latest.values():
        if t["status"]=="active":totals[t["currency"]]+=dec(t["mwh"])*dec(t["price"])
    return dict(as_of=d["trade_cutoff"],revision_count=len(seen),active_ids=sorted(k for k,v in latest.items() if v["status"]=="active"),cancelled_ids=sorted(k for k,v in latest.items() if v["status"]=="cancelled"),signed_notional_by_currency={k:str(v.quantize(Decimal(".01"))) for k,v in totals.items()},notice="Synthetic quantity × price only; not market settlement, P&L, FX, risk or invoice.")
def maintenance(d):
    train=d["maintenance"]["train"];test=d["maintenance"]["test"]
    require(bool(train) and bool(test),"train/test required")
    require(not ({r["asset"] for r in train}&{r["asset"] for r in test}),"asset leakage")
    for r in train+test:
        require(type(r["label"]) is int and r["label"] in (0,1),"binary label required")
        require(utc(r["label_observed_utc"])>utc(r["cutoff_utc"]),"label must be future outcome")
        number(r["vibration"]);number(r["temperature"])
    require(max(utc(r["label_observed_utc"]) for r in train)<min(utc(r["cutoff_utc"]) for r in test),"temporal leakage")
    # Fit a simple one-feature threshold on train ONLY, deterministic tie break.
    values=sorted({r["vibration"] for r in train})
    thresholds=[values[0]]+[(a+b)/2 for a,b in zip(values,values[1:])]+[values[-1]+1]
    threshold=min(thresholds,key=lambda t:(sum(int(r["vibration"]>=t)!=r["label"] for r in train),t))
    counts=dict(tp=0,tn=0,fp=0,fn=0)
    for r in test:
        pred=int(r["vibration"]>=threshold)
        counts[("tp" if pred else "fn") if r["label"] else ("fp" if pred else "tn")]+=1
    return dict(train_count=len(train),test_count=len(test),fitted_threshold=threshold,confusion=counts,notice="Deliberately small synthetic labels; threshold classifier exercise, no actual predictive performance, failure forecast or recommendation.")
def allowed(obj,role):
    return isinstance(role,str) and bool(role) and role in obj["roles"]
def words(s):return set(re.findall(r"[a-z0-9]+",s.lower()))
def lexical(d,role,query):
    return [i for n,i in sorted(((-len(words(query)&words(x["text"])),x["id"]) for x in d["documents"] if allowed(x,role))) if n<0]
def graph(d,role,start,max_hops=2):
    require(type(max_hops) is int and 0<=max_hops<=3,"bounded traversal only")
    nodes={x["id"]:x for x in d["nodes"]};docs={x["id"]:x for x in d["documents"]}
    queue=deque([(start,0,[])]);seen=set();found={}
    while queue:
        k,depth,path=queue.popleft()
        if k in seen or k not in nodes or not allowed(nodes[k],role):continue
        seen.add(k);doc=nodes[k].get("doc")
        if doc in docs and allowed(docs[doc],role):found[doc]=path
        if depth<max_hops:
            for e in d["edges"]:
                if e["from"]==k and allowed(e,role) and e["to"] in nodes and allowed(nodes[e["to"]],role):
                    queue.append((e["to"],depth+1,path+[e["id"]]))
    return found
def retrieval(d,enhance=False):
    rows=[];leaks=0
    for q in d["retrieval_cases"]:
        base=lexical(d,q["role"],q["query"])
        paths=graph(d,q["role"],q["start"]) if enhance else {}
        ids=sorted(set(base)|set(paths))
        permitted={x["id"] for x in d["documents"] if allowed(x,q["role"])}
        leaks+=len(set(ids)-permitted)
        rows.append(dict(case=q["id"],retrieved=ids,graph_paths=paths,expected_ids=q["expected"],expected_hits=len(set(ids)&set(q["expected"])),abstain=not bool(ids)))
    return dict(cases=rows,leakage_count=leaks,notice="Lexical/graph retrieval fixture; no embeddings, index, LLM, actual enforcement or grounded-answer score.")
METHODS={"EU01":telemetry,"EU02":etrm,"EU03":maintenance,"EU04":retrieval,"EU05":lambda d:retrieval(d,True)}
def run(which,out):
    check();d=fixture();require(which=="all" or which in METHODS,"unknown demo")
    out=Path(out).expanduser().resolve();require(not out.is_relative_to(ROOT),"private output outside repo")
    out.mkdir(mode=0o700,parents=False,exist_ok=False)
    results=[]
    for k,fn in METHODS.items():
        if which!="all" and which!=k:continue
        p=out/(k+".json");write(p,dict(mode="SYNTHETIC_OFFLINE",use_case=k,result=fn(d)));results.append({"use_case":k,"file":p.name,"sha256":sha(p)})
    manifest=dict(status="SYNTHETIC_EXECUTED",mode="SYNTHETIC_OFFLINE",recorded_at=datetime.now(timezone.utc).isoformat(),fixture_sha256=sha(HERE/"data/fixture.json"),code_sha256=sha(Path(__file__)),results=results,live_calls=0,approval=False)
    write(out/"manifest.json",manifest);print(json.dumps(manifest,indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("check");q=sub.add_parser("run");q.add_argument("case");q.add_argument("--out",required=True)
    q=sub.add_parser("plan");q.add_argument("case")
    a=p.parse_args()
    try:
        if a.cmd=="check":print(f"Utility accelerator checks passed: {len(check())} use cases, 12 sources; no cloud calls.")
        elif a.cmd=="run":run(a.case,a.out)
        else:print(json.dumps(next(x for x in check() if x["id"]==a.case),indent=2))
        return 0
    except (OSError,ValueError,KeyError,TypeError,StopIteration,ArithmeticError) as e:
        print("BLOCKED:",str(e),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
