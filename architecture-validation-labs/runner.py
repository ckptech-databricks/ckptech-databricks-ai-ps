"""V3.4 offline fixtures and imported observation assessment; no cloud calls."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import offline
import derive
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def load(p):
    return json.loads(p.read_text(encoding="utf-8"))
def write(p,o):
    p.write_text(json.dumps(o,indent=2,allow_nan=False)+"\n",encoding="utf-8")
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def canonical(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
def now():
    return datetime.now(timezone.utc).isoformat()
def timestamp(value):
    d=datetime.fromisoformat(value)
    if d.tzinfo is None or d>datetime.now(timezone.utc):
        raise ValueError("timestamp must be timezone-aware and not future")
    return d
def commit():
    try:return subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True,timeout=10).strip()
    except (OSError,subprocess.SubprocessError):return "unavailable"
def catalog():
    return {x["id"]:x for x in load(HERE/"catalog.json")}
def fixtures():
    return load(HERE/"fixtures/synthetic.json")["labs"]
def check():
    c=catalog();fx=fixtures();kb=load(ROOT/"knowledge-base/routing.json")
    claims={v["id"] for v in load(ROOT/"knowledge-base/claims.json")}
    stages={s["id"] for s in load(ROOT/"presales-execution/stage-routing.json")}
    req={q["id"] for q in load(ROOT/"examples/utility/engagement.json")["requirements"]}
    gates=set(load(ROOT/"orchestration/policy.json")["gates"])
    assert len(load(HERE/"catalog.json"))==15 and set(c)==set(fx)==set(offline.METHODS)=={f"L{i:02}" for i in range(1,16)}
    for k,v in c.items():
        assert set(v["claims"])<=claims and set(v["requirements"])<=req and set(v["stages"])<=stages
        assert set(v["skills"])<=set(kb["skills"]) and set(v["agents"])<=set(kb["agents"])
        assert set(v["gates"])<=gates
        assert (HERE/"labs"/(k.lower()+"-"+v["slug"])/"README.md").is_file()
        assert v["native"]=="observation only" or (HERE/v["native"]).is_file()
        assert len({x["metric"] for x in v["rules"]})==len(v["rules"])
        assert all(x["op"] in ("eq","le","ge") for x in v["rules"])
    return c
def private_path(p):
    p=p.expanduser().resolve()
    if p.is_relative_to(ROOT):
        raise ValueError("private run inputs/outputs must be outside repository")
    return p
def new_output(p):
    p=private_path(p)
    p.mkdir(mode=0o700,parents=False,exist_ok=False)
    return p
def offline_result(lab):
    f=fixtures()[lab];actual=offline.METHODS[lab](f["input"])
    return dict(lab=lab,mode="SYNTHETIC_OFFLINE",status="FIXTURE_PASS" if actual==f["expected"] else "FIXTURE_FAIL",
                expected=f["expected"],actual=actual,input_sha256=canonical(f["input"]),
                notice="Reference calculation only, not Databricks, security enforcement or measured performance.")
def run_offline(which,out):
    c=check();ids=list(c) if which=="all" else [which]
    if any(x not in c for x in ids):raise ValueError("unknown lab")
    out=new_output(out);results=[]
    for lab in ids:
        res=offline_result(lab);write(out/(lab+".json"),res);results.append(res)
    manifest=dict(mode="SYNTHETIC_OFFLINE",commit=commit(),started_or_recorded=now(),catalog_sha256=sha(HERE/"catalog.json"),fixture_sha256=sha(HERE/"fixtures/synthetic.json"),runner_sha256=sha(Path(__file__)),algorithm_sha256=sha(HERE/"offline.py"),results=[{"lab":v["lab"],"status":v["status"],"artifact":v["lab"]+".json","sha256":sha(out/(v["lab"]+".json"))} for v in results])
    write(out/"manifest.json",manifest)
    print(json.dumps(manifest,indent=2))
    return 0 if all(v["status"]=="FIXTURE_PASS" for v in results) else 2
def plan_template(lab):
    c=catalog()[lab]
    return dict(lab=lab,mode="AUTHORIZED_WORKSPACE",registered_at="",authorization_reference="",owner_role="",scope={"cloud":"","region":"","runtime_or_warehouse":"","sandbox_identifier":"","identity_roles":"","data_version":"","workload_and_baseline":"","measurement_method":"","budget_and_stop_rule":"","comparison_conditions":""},targets={x["metric"]:None for x in c["rules"] if x["value"]=="target"},notice="Blank template only. Fill in private before execution; never include credentials.")
def text(v):
    return isinstance(v,str) and bool(v.strip())
def number(v):
    return type(v) in (int,float) and math.isfinite(v)
def valid_metric(name,value):
    if not number(value):return False
    if name not in ("quality_gain","incremental_cost") and value<0:return False
    if name.endswith("_rate") and not 0<=value<=1:return False
    if name=="quality_gain" and not -1<=value<=1:return False
    if name.endswith(("_count","_cases","_rows","_keys","_ids","_trials","_records","_controls","_events","_grants","_units")) or name in ("observations","unauthorized_actions","fabricated_evidence","replay_difference"):
        return int(value)==value
    return True
def validate_plan(lab,plan):
    if plan.get("lab")!=lab or plan.get("mode")!="AUTHORIZED_WORKSPACE":
        raise ValueError("plan lab/mode mismatch")
    t=timestamp(plan["registered_at"])
    if not text(plan.get("authorization_reference")) or not text(plan.get("owner_role")):
        raise ValueError("authorization and owner required")
    scope=plan["scope"]
    if set(scope)!=set(plan_template(lab)["scope"]) or not all(text(x) for x in scope.values()):
        raise ValueError("complete scoped plan required")
    rules=catalog()[lab]["rules"]
    if set(plan["targets"])!={x["metric"] for x in rules if x["value"]=="target"}:
        raise ValueError("target fields mismatch")
    for k,v in plan["targets"].items():
        if not valid_metric(k,v):raise ValueError("invalid target "+k)
    return t
def assess(lab,plan,obs,bundle_dir):
    t=validate_plan(lab,plan)
    if obs.get("lab")!=lab or obs.get("mode")!="OPERATOR_REPORTED_WORKSPACE" or obs.get("plan_sha256")!=canonical(plan):
        raise ValueError("observation plan/mode mismatch")
    start=timestamp(obs["started_at"]);end=timestamp(obs["ended_at"])
    if not t<=start<=end:
        raise ValueError("registration/execution ordering invalid")
    if not text(obs.get("operator_role")) or not text(obs.get("execution_reference")) or obs.get("scope")!=plan["scope"]:
        raise ValueError("missing operator/execution reference or changed scope")
    if obs.get("conditions_confirmed") is not True or not text(obs.get("limitations")):
        raise ValueError("conditions and limitations required")
    if not isinstance(obs.get("failures"),list) or not all(text(x) for x in obs["failures"]):
        raise ValueError("failures must be explicit array")
    artifacts=obs["artifacts"];raw=bundle_dir.resolve()
    if not isinstance(artifacts,list) or not artifacts:
        raise ValueError("raw artifacts required")
    paths=set()
    for a in artifacts:
        rel=Path(a["path"])
        p=(raw/rel).resolve()
        if rel.is_absolute() or ".." in rel.parts or not p.is_relative_to(raw) or not p.is_file() or p.stat().st_size==0 or sha(p)!=a["sha256"] or str(p) in paths:
            raise ValueError("invalid, missing, duplicate or changed raw artifact")
        paths.add(str(p))
    rules=catalog()[lab]["rules"];metrics=obs["metrics"]
    if set(metrics)!={r["metric"] for r in rules}:
        raise ValueError("metric fields mismatch")
    checks=[]
    for r in rules:
        k=r["metric"];v=metrics[k]
        if not valid_metric(k,v):raise ValueError("invalid metric "+k)
        target=plan["targets"][k] if r["value"]=="target" else r["value"]
        ok={"eq":lambda:v==target,"le":lambda:v<=target,"ge":lambda:v>=target}[r["op"]]()
        checks.append(dict(metric=k,observed_reported=v,op=r["op"],target=target,met=ok))
    status="REVIEW_REQUIRED" if all(x["met"] for x in checks) and not obs["failures"] else "METRIC_FAIL"
    return dict(lab=lab,mode="OPERATOR_REPORTED_WORKSPACE",status=status,checks=checks,failures=obs["failures"],artifact_count=len(artifacts),plan_sha256=canonical(plan),observations_sha256=canonical(obs),notice="Reported metrics and artifact hashes checked only. Actual execution, raw metric derivation, authorization, scope and semantic validity require independent review; never auto-promote to evidence or approval.")
def bundle_template(lab,plan):
    validate_plan(lab,plan)
    return dict(lab=lab,mode="OPERATOR_REPORTED_WORKSPACE",plan_sha256=canonical(plan),started_at="",ended_at="",operator_role="",execution_reference="",scope=plan["scope"],conditions_confirmed=False,limitations="",failures=[],artifacts=[],metrics={x["metric"]:None for x in catalog()[lab]["rules"]})
def sql_render(lab,prefix=None):
    if lab not in catalog():raise ValueError("unknown lab")
    p=HERE/"sql"/(lab+".sql")
    if not p.is_file():raise ValueError("no SQL starter for lab")
    s=p.read_text()
    if "{{P}}" in s:
        if not prefix or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\.[A-Za-z_][A-Za-z0-9_]*\.v34_[a-z0-9_]{6,48}",prefix):
            raise ValueError("use dedicated catalog.schema.v34_<unique_run_id> prefix")
        s=s.replace("{{P}}",prefix)
    return s
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("check");sub.add_parser("list")
    q=sub.add_parser("hash");q.add_argument("file",type=Path)
    q=sub.add_parser("plan-hash");q.add_argument("file",type=Path)
    q=sub.add_parser("bundle-template");q.add_argument("lab");q.add_argument("--plan",type=Path,required=True)
    q=sub.add_parser("derive");q.add_argument("lab");q.add_argument("--cases",type=Path,required=True)
    for name in ("plan","template","sql"):
        q=sub.add_parser(name);q.add_argument("lab")
        if name=="sql":q.add_argument("--prefix")
    q=sub.add_parser("offline");q.add_argument("lab");q.add_argument("--out",type=Path,required=True)
    q=sub.add_parser("assess");q.add_argument("lab");q.add_argument("--plan",type=Path,required=True);q.add_argument("--observations",type=Path,required=True);q.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    try:
        c=check()
        if a.cmd=="check":print(f"Lab catalog checks passed: {len(c)} labs; no cloud calls.")
        elif a.cmd=="list":print(json.dumps(list(c.values()),indent=2))
        elif a.cmd=="hash":print(sha(private_path(a.file)))
        elif a.cmd=="plan-hash":print(canonical(load(private_path(a.file))))
        elif a.cmd=="bundle-template":print(json.dumps(bundle_template(a.lab,load(private_path(a.plan))),indent=2))
        elif a.cmd=="derive":print(json.dumps(derive.metrics(a.lab,load(private_path(a.cases))),indent=2,allow_nan=False))
        elif a.cmd=="plan":
            print(json.dumps(dict(c[a.lab],status="PLAN_ONLY",notice="No specialist or model invoked."),indent=2))
        elif a.cmd=="template":print(json.dumps(plan_template(a.lab),indent=2))
        elif a.cmd=="sql":print(sql_render(a.lab,a.prefix))
        elif a.cmd=="offline":return run_offline(a.lab,a.out)
        elif a.cmd=="assess":
            plan=load(private_path(a.plan));obs_path=private_path(a.observations)
            out=new_output(a.out)
            try:
                result=assess(a.lab,plan,load(obs_path),obs_path.parent)
            except (OSError,ValueError,KeyError,TypeError,AttributeError) as ex:
                result=dict(lab=a.lab,status="BLOCKED",error=str(ex),notice="No observed result accepted.")
            result["recorded_at"]=now();result["commit"]=commit();result["catalog_sha256"]=sha(HERE/"catalog.json")
            write(out/"assessment.json",result);print(json.dumps(result,indent=2))
            return 0 if result["status"]=="REVIEW_REQUIRED" else 2
        return 0
    except (OSError,ValueError,KeyError,TypeError,AssertionError,AttributeError) as ex:
        print("BLOCKED:",str(ex),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
