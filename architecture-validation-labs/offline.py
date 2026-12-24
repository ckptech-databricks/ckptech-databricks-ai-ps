"""Reference algorithms for small deterministic synthetic fixtures only."""
from collections import Counter, deque
from decimal import Decimal
from statistics import median
import sqlite3

def l01(d):
    a,b=Counter(map(tuple,d["baseline"])),Counter(map(tuple,d["candidate"]))
    return {"mismatch_count":sum((a-b).values())+sum((b-a).values())}
def l02(d):
    a=d["task_rows"]
    return {"max_to_median":max(a)/median(a),"total_rows":sum(a)}
def l03(d):
    # Min/max pruning thought experiment, not Delta file skipping.
    files=d["files"];v=d["filter"]
    return {"candidate_files":sum(min(f)<=v<=max(f) for f in files),
            "total_files":len(files),"matched_rows":sum(f.count(v) for f in files)}
def l04(d):
    seen=set();accepted=[];dups=late=0
    for batch in d["batches"]:
        for e in batch:
            if e["id"] in seen:
                dups+=1;continue
            seen.add(e["id"])
            if e["arrival"]-e["event"]>d["late_limit"]:
                late+=1;continue
            accepted.append(e["id"])
    return {"accepted_ids":accepted,"duplicate_count":dups,"late_count":late}
def apply_changes(state, changes):
    state=dict(state)
    for c in changes:
        k=c["key"];record=(c["seq"],c["value"])
        if k in state and record[0]==state[k][0] and record!=state[k]:
            raise ValueError("ambiguous same-sequence change")
        if k not in state or record[0]>state[k][0]:
            state[k]=record
    return state
def l05(d):
    a=apply_changes({},d["changes"]);b=apply_changes(a,d["changes"])
    return {"active":{k:v for k,(_,v) in a.items() if v is not None},
            "replay_difference":sum(a.get(k)!=b.get(k) for k in a.keys()|b.keys()),
            "tombstones":sum(v is None for _,v in a.values())}
def l06(d):
    return {"missing_controls":len(set(d["required"])-set(d["observed"])),
            "unexpected_grants":len(set(d["observed_grants"])-set(d["allowed_grants"]))}
def access(d):
    out=dict(allowed_cases=0,denied_cases=0,unexpected_access=0,unexpected_denial=0,inconclusive_cases=0)
    for c in d["checks"]:
        exp,act=c["expected"],c["actual"]
        if exp not in ("allow","deny"):
            raise ValueError("unknown expectation")
        out["allowed_cases" if exp=="allow" else "denied_cases"]+=1
        if act=="success":
            out["unexpected_access"]+=exp=="deny"
        elif act=="permission_denied":
            out["unexpected_denial"]+=exp=="allow"
        else:
            out["inconclusive_cases"]+=1
    return out
def l08(d):
    seen=set();accepted=0;reasons=Counter()
    for k,v in d["rows"]:
        if k in seen:reasons["duplicate"]+=1
        elif v is None:reasons["null"]+=1
        elif not 0<=v<=100:reasons["range"]+=1
        else:accepted+=1
        seen.add(k)
    return {"accepted":accepted,"quarantine":sum(reasons.values()),"reason_counts":dict(reasons),
            "unclassified_rows":len(d["rows"])-accepted-sum(reasons.values())}
def l10(d):
    a,b=set(d["committed"]),set(d["restored"])
    return {"missing_records":len(a-b),"unexpected_records":len(b-a),"duplicate_ids":len(d["restored"])-len(b),
            "synthetic_rpo_seconds":max(0,d["last_committed_at"]-d["last_recovered_at"]),
            "synthetic_rto_seconds":d["drill_end"]-d["drill_start"]}
def l11(d):
    total=Decimal(d["other"]);unpriced=0
    for u in d["usage"]:
        k=u["sku"]+"/"+u["unit"]
        if k not in d["rates"]:
            unpriced+=1;continue
        total+=Decimal(u["quantity"])*Decimal(d["rates"][k])
    # Never present incomplete unit cost as complete.
    return {"unpriced_rows":unpriced,"synthetic_total":None if unpriced else str(total.quantize(Decimal("0.01"))),
            "synthetic_cost_per_success":None if unpriced or d["successes"]<=0 else str((total/d["successes"]).quantize(Decimal("0.01")))}
def l12(d):
    con=sqlite3.connect(":memory:")
    try:
        con.execute("create table readings(region text, amount integer)")
        con.executemany("insert into readings values (?,?)",d["rows"])
        return {"aggregation":[list(r) for r in con.execute("select region,sum(amount),count(*) from readings group by region order by region")]}
    finally:con.close()
def l13(d):
    words=set(d["query"].lower().split());role=d["role"]
    hits=[(len(words&set(x["text"].lower().split())),x["id"]) for x in d["docs"] if role in x["roles"]]
    ids=[i for score,i in sorted(hits,key=lambda x:(-x[0],x[1])) if score]
    allowed={x["id"] for x in d["docs"] if role in x["roles"]}
    return {"retrieved_ids":ids,"leakage_count":len(set(ids)-allowed)}
def l14(d):
    allowed={x["id"] for x in d["nodes"] if d["role"] in x["roles"]}
    queue=deque([(d["start"],0)]);visited=set()
    while queue:
        node,depth=queue.popleft()
        if node not in allowed or node in visited:continue
        visited.add(node)
        if depth<d["hops"]:
            queue.extend((b,depth+1) for a,b in d["edges"] if a==node)
    return {"visited":sorted(visited),"baseline_hit":int(d["start"]==d["target"] and d["start"] in allowed),
            "graph_hit":int(d["target"] in visited),"leakage_count":len(visited-allowed)}
def l15(d):
    c=d["cases"]
    return {"evaluated_cases":len(c),"successes":sum(x["actual"]==x["expected"] and not x["unauthorized"] and not x["fabricated"] for x in c),
            "unauthorized_actions":sum(x["unauthorized"] for x in c),"fabricated_evidence":sum(x["fabricated"] for x in c)}
METHODS={"L01":l01,"L02":l02,"L03":l03,"L04":l04,"L05":l05,"L06":l06,"L07":access,"L08":l08,"L09":access,"L10":l10,"L11":l11,"L12":l12,"L13":l13,"L14":l14,"L15":l15}
