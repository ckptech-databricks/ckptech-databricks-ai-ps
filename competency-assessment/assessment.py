"""V3.8 evidence-backed practice assessment; no live model or workspace calls."""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
MATRIX=ROOT/"docs/02-competency-framework/competency-matrix.csv"
KINDS={"response","design","experiment","defense","repeat_decision","ai_trace"}
AI_IDS={"C03","C13","C32"}
def load(p):return json.loads(p.read_text(encoding="utf-8"))
def dump(x):return json.dumps(x,indent=2,ensure_ascii=False,allow_nan=False)+"\n"
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def text(x):return isinstance(x,str) and bool(x.strip())
def level(x):return type(x) is int and 0<=x<=4
def date(s):
    d=datetime.fromisoformat(s)
    require(d.tzinfo is not None and d<=datetime.now(timezone.utc),"review date must be timezone-aware and not future")
    return d
def private(p):
    p=Path(p).expanduser().resolve()
    require(not p.is_relative_to(ROOT),"private inputs and outputs must be outside repository")
    return p
def catalog():return load(HERE/"catalog.json")
def rubric():return load(HERE/"rubric.json")
def version_hash():return digest({"catalog":catalog(),"rubric":rubric(),"original_matrix":sha(MATRIX)})
def check():
    c=catalog()
    with MATRIX.open(encoding="utf-8",newline="") as f:original=list(csv.DictReader(f))
    require(len(c)==len(original)==32 and sum(x["hours"] for x in c)==180,"original coverage/hours")
    claims={x["id"] for x in load(ROOT/"knowledge-base/claims.json")}
    labs={x["id"] for x in load(ROOT/"architecture-validation-labs/catalog.json")}
    cases={x["id"] for x in load(ROOT/"energy-utility-accelerator/catalog.json")}
    for i,(x,y) in enumerate(zip(c,original),1):
        require(x["id"]==f"C{i:02}" and x["competency"]==y["competency"] and x["week"]==int(y["week"]) and x["responsibility"]==y["primary responsibility"] and x["target"]==int(y["target level"][1:]) and x["hours"]==int(y["hours"]) and x["priority"]==y["priority"],"original matrix mismatch")
        require(set(x["claims"])<=claims and set(x["labs"])<=labs and set(x["use_cases"])<=cases,"invalid reference")
        require((ROOT/x["roadmap"]).is_file() and text(x["challenge"]),"missing challenge or roadmap")
    require(set(rubric()["dimensions"])=={"problem_framing","causal_understanding","tradeoffs","evidence","communication"},"rubric mismatch")
    return c
def template(candidate,mode,phase):
    c=check();r=rubric()
    require(text(candidate) and len(candidate)<=80 and mode in r["modes"] and phase in r["phases"],"candidate, mode or phase invalid")
    return dict(version="3.8",catalog_hash=version_hash(),candidate=candidate,mode=mode,phase=phase,reviewer="",independent=False,reviewed_at="",conditions="",entries=[dict(id=x["id"],status="NOT_ASSESSED",level=None,dimensions={k:None for k in r["dimensions"]},critical={k:None for k in r["critical"]},rationale="",assistance="",artifacts=[]) for x in c])
def evidence(items,folder):
    require(isinstance(items,list) and bool(items),"actual artifact required")
    paths=set();kinds=set()
    for a in items:
        require(set(a)=={"path","sha256","kind","excerpt"} and a["kind"] in KINDS and text(a["excerpt"]),"invalid evidence fields")
        rel=Path(a["path"]);p=(folder/rel).resolve()
        require(not rel.is_absolute() and ".." not in rel.parts and p.is_relative_to(folder) and not p.is_relative_to(ROOT) and p.is_file() and p.stat().st_size>0 and str(p) not in paths,"missing, duplicate or unsafe artifact")
        require(re.fullmatch(r"[0-9a-f]{64}",a["sha256"]) is not None and sha(p)==a["sha256"],"artifact hash mismatch")
        require(a["excerpt"] in p.read_text(encoding="utf-8"),"evidence excerpt not present")
        paths.add(str(p));kinds.add(a["kind"])
    require(bool(kinds&{"response","design"}),"learner response/design evidence required")
    return kinds
def assess(bundle,folder):
    c=check();r=rubric();folder=private(folder)
    require(bundle["version"]=="3.8" and bundle["catalog_hash"]==version_hash(),"catalog/version mismatch")
    require(text(bundle["candidate"]) and bundle["mode"] in r["modes"] and bundle["phase"] in r["phases"],"invalid review header")
    entries=bundle["entries"]
    require([x["id"] for x in entries]==[x["id"] for x in c],"ordered complete competency coverage required")
    has_review=any(x["status"]=="REVIEWED" for x in entries)
    if has_review:
        require(text(bundle["reviewer"]) and bundle["reviewer"].strip().casefold()!=bundle["candidate"].strip().casefold() and bundle["independent"] is True and text(bundle["conditions"]),"independent reviewer and assessment conditions required")
        date(bundle["reviewed_at"])
    else:
        require(bundle["reviewed_at"]=="" or bool(date(bundle["reviewed_at"])),"invalid review date")
    out=[]
    for x,t in zip(entries,c):
        require(set(x["dimensions"])==set(r["dimensions"]) and set(x["critical"])==set(r["critical"]),"rubric fields mismatch")
        base={k:t[k] for k in ("id","competency","week","target","priority","hours","roadmap","challenge","labs","use_cases")}
        if x["status"]=="NOT_ASSESSED":
            require(x["level"] is None and all(v is None for v in x["dimensions"].values()) and all(v is None for v in x["critical"].values()) and x["artifacts"]==[] and x["rationale"]==x["assistance"]=="","unassessed row has review data")
            out.append(dict(base,status="NOT_ASSESSED",level=None,gap=None,dimensions=None,failed_critical=[],recommendation="Complete baseline or current challenge; request independent review."))
            continue
        require(x["status"]=="REVIEWED" and level(x["level"]) and all(level(v) for v in x["dimensions"].values()) and all(type(v) is bool for v in x["critical"].values()) and text(x["rationale"]),"invalid reviewed level, dimensions, critical checks or rationale")
        require(x["assistance"]=="" if bundle["mode"]=="unassisted" else text(x["assistance"]),"declare assistance separately by mode")
        kinds=evidence(x["artifacts"],folder)
        require(bundle["mode"]!="unassisted" or "ai_trace" not in kinds,"unassisted AI trace inconsistent")
        failed=[k for k,v in x["critical"].items() if not v]
        if failed:
            out.append(dict(base,status="BLOCKED",level=None,gap=None,dimensions=x["dimensions"],failed_critical=failed,recommendation="Resolve critical failure and obtain new independent review."))
            continue
        if x["level"]>=3:require("experiment" in kinds,"L3+ observed experiment/troubleshooting required")
        if x["level"]==4:require({"defense","repeat_decision"}<=kinds,"L4 independent defense and repeat decision required")
        if x["level"]>=3 and t["id"] in AI_IDS and bundle["mode"]=="assisted":
            require("ai_trace" in kinds,"assisted AI competency requires actual trace")
        gap=max(0,t["target"]-x["level"])
        out.append(dict(base,status="GAP" if gap else "TARGET_MET",level=x["level"],gap=gap,dimensions=x["dimensions"],failed_critical=[],recommendation="Repeat targeted challenge and review evidence." if gap else "Maintain and revalidate with a new scenario."))
    counts=Counter(x["status"] for x in out)
    reviewed=counts["GAP"]+counts["TARGET_MET"]
    def order(x):
        return (0 if x["status"]=="BLOCKED" else 1 if x["status"]=="NOT_ASSESSED" and x["priority"]=="critical" else 2 if x["status"]=="GAP" else 3 if x["status"]=="NOT_ASSESSED" else 4,0 if x["priority"]=="critical" else 1,-(x["gap"] or 0),x["week"],x["id"])
    recommendations=[{k:x[k] for k in ("id","competency","status","gap","week","roadmap","challenge","labs","use_cases","recommendation")} for x in sorted(out,key=order) if x["status"]!="TARGET_MET"]
    weeks=[]
    for w in range(1,13):
        rr=[x for x in out if x["week"]==w]
        weeks.append(dict(week=w,total=len(rr),reviewed=sum(x["level"] is not None for x in rr),target_met=sum(x["status"]=="TARGET_MET" for x in rr),blocked=sum(x["status"]=="BLOCKED" for x in rr),not_assessed=sum(x["status"]=="NOT_ASSESSED" for x in rr)))
    return dict(status="NO_REVIEWED_LEVELS" if not reviewed else "PRACTICE_REVIEW_RECORDED",candidate=bundle["candidate"],mode=bundle["mode"],phase=bundle["phase"],reviewed_at=bundle["reviewed_at"],catalog_hash=bundle["catalog_hash"],review_sha256=digest(bundle),total=32,reviewed=reviewed,target_met=counts["TARGET_MET"],gap_count=counts["GAP"],blocked=counts["BLOCKED"],not_assessed=counts["NOT_ASSESSED"],coverage_pct=100*reviewed/32,target_attainment_pct=100*counts["TARGET_MET"]/32,rows=out,weeks=weeks,recommendations=recommendations,notice="Reviewer record consistency only. No identity or semantic verification, professional certification, live execution or customer approval.")
def report_from(p):
    p=private(p);return assess(load(p),p.parent)
def compare(a,b,kind):
    require(a["candidate"]==b["candidate"] and a["catalog_hash"]==b["catalog_hash"],"candidate or catalog mismatch")
    if kind=="progress":
        require(a["mode"]==b["mode"] and a["phase"]=="baseline" and b["phase"]=="current","same mode baseline/current required")
        if a["reviewed_at"] and b["reviewed_at"]:require(date(a["reviewed_at"])<date(b["reviewed_at"]),"current review must be later")
    else:require(a["mode"]=="unassisted" and b["mode"]=="assisted" and a["phase"]==b["phase"],"same phase separate modes required")
    rows=[]
    for x,y in zip(a["rows"],b["rows"]):
        delta=y["level"]-x["level"] if x["level"] is not None and y["level"] is not None else None
        rows.append(dict(id=x["id"],competency=x["competency"],first_status=x["status"],second_status=y["status"],first_level=x["level"],second_level=y["level"],difference=delta))
    return dict(kind=kind,first_review_sha256=a["review_sha256"],second_review_sha256=b["review_sha256"],jointly_reviewed=sum(x["difference"] is not None for x in rows),higher=sum(x["difference"] is not None and x["difference"]>0 for x in rows),lower=sum(x["difference"] is not None and x["difference"]<0 for x in rows),unchanged=sum(x["difference"]==0 for x in rows),rows=rows,notice="Descriptive reviewed-level differences only; missing/blocked never imputed. No causal AI uplift or certification.")
def emit(o,path=None):
    s=dump(o)
    if path:
        p=private(path)
        with p.open("x",encoding="utf-8") as f:f.write(s)
    else:print(s,end="")
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("check")
    q=sub.add_parser("challenge");q.add_argument("id")
    q=sub.add_parser("template");q.add_argument("--candidate",required=True);q.add_argument("--mode",required=True);q.add_argument("--phase",required=True);q.add_argument("--out",required=True)
    q=sub.add_parser("hash");q.add_argument("file")
    q=sub.add_parser("assess");q.add_argument("review");q.add_argument("--out")
    q=sub.add_parser("progress");q.add_argument("--baseline",required=True);q.add_argument("--current",required=True);q.add_argument("--out")
    q=sub.add_parser("compare-modes");q.add_argument("--unassisted",required=True);q.add_argument("--assisted",required=True);q.add_argument("--out")
    a=p.parse_args()
    try:
        if a.cmd=="check":print(f"Competency checks passed: {len(check())} original competencies, 180 hours; no learner scores.")
        elif a.cmd=="challenge":emit(next(x for x in check() if x["id"]==a.id))
        elif a.cmd=="template":emit(template(a.candidate,a.mode,a.phase),a.out)
        elif a.cmd=="hash":print(sha(private(a.file)))
        elif a.cmd=="assess":
            result=report_from(a.review);emit(result,a.out)
            return 2 if result["blocked"] else 0
        elif a.cmd=="progress":emit(compare(report_from(a.baseline),report_from(a.current),"progress"),a.out)
        elif a.cmd=="compare-modes":emit(compare(report_from(a.unassisted),report_from(a.assisted),"modes"),a.out)
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError,StopIteration,ArithmeticError) as e:
        print("BLOCKED:",str(e),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
