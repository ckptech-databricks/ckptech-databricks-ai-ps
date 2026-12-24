#!/usr/bin/env python3
"""Deterministic planning and structural evidence validation; no network/model calls."""
import argparse, hashlib, json, sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

POLICY_PATH = Path(__file__).with_name('policy.json')
POLICY = json.loads(POLICY_PATH.read_text())

def read(p):
    return json.loads(p.read_text())

def dump(p, obj):
    p.write_text(json.dumps(obj, indent=2) + '\n')

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def valid_date(x):
    try:
        return nonempty(x) and date.fromisoformat(x) <= date.today()
    except (TypeError, ValueError):
        return False

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def digest(folder):
    records = {'engagement':read(folder/'engagement.json'), 'evidence':read(folder/'evidence.json'), 'policy':POLICY}
    return hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

def init(folder, identifier):
    folder.mkdir(parents=True, exist_ok=False)
    (folder/'artifacts').mkdir()
    dump(folder/'engagement.json', dict(id=identifier,title='',scope='',tags=[],requirements=[],reviewers=[],risks=[]))
    dump(folder/'evidence.json', [])
    dump(folder/'approvals.json', [])

def plan(folder):
    e = read(folder/'engagement.json')
    tags = e['tags']
    if not isinstance(tags,list) or any(t not in POLICY['routes'] for t in tags):
        raise ValueError('Unknown workload tag; use '+', '.join(POLICY['routes']))
    chosen = set(POLICY['always'])
    for tag in tags: chosen.update(POLICY['routes'][tag])
    agents = {1:'platform_architect',2:'data_performance',3:'data_performance',4:'platform_architect',5:'security_reviewer',6:'commercial_advisor',7:'ai_architect',8:'presales_advisor',9:'presales_advisor',10:'data_performance',11:'commercial_advisor',12:'red_team',13:'presales_advisor',14:'platform_architect'}
    order = [8,1,4,5,2,3,7,14,6,11,9,10,12,13]
    tasks = []
    for i in order:
        if i in chosen:
            stage = 'intake' if i==8 else 'challenge' if i==12 else 'readout-draft' if i==13 else 'advisor-draft'
            tasks.append(dict(stage=stage,skill=POLICY['skills'][str(i)],agent=agents[i],output=f'drafts/AI-{i:02}.md',mode='read-only analysis; parent writes draft',depends_on=['AI-08 discovery'] if stage=='advisor-draft' else ['all advisor drafts and available specialist evidence'] if i==12 else ['red team and validation report'] if i==13 else []))
    tasks.insert(-1,dict(stage='validation',skill='evidence-validation',agent='evidence_reviewer',output='drafts/validation-report.md',mode='read-only; real humans attest',depends_on=['red team','specialist evidence']))
    return dict(engagement=e['id'],scope=e['scope'],tags=tags,task_packets=tasks,notice='Plan only. No agents or tests executed. Obtain human specialist evidence before final validation.')

SOURCE_FIELDS={'official-doc':['url','section','checked_on','applicability'], 'experiment':['run_id','procedure','expected','observed','environment'], 'commercial-record':['reference','currency','basis'], 'human-review':['review_reference','summary']}

def validate(folder):
    folder=folder.resolve()
    eng, evidence, approvals = [read(folder/f'{n}.json') for n in ('engagement','evidence','approvals')]
    errors=[]
    def check(ok,msg):
        if not ok: errors.append(msg)
        return ok
    if not isinstance(eng,dict) or not isinstance(evidence,list) or not isinstance(approvals,list):
        raise ValueError('Expected engagement object and evidence/approval arrays')
    for k in ('id','title','scope'): check(nonempty(eng.get(k)),f'Missing engagement {k}')
    for k in ('requirements','reviewers','risks','tags'):
        if not isinstance(eng.get(k),list): raise ValueError(f'{k} must be array')
    check(bool(eng['tags']) and all(isinstance(t,str) and t in POLICY['routes'] for t in eng['tags']),'Missing or invalid workload tags')
    roles={}; reqs={}; pairs=set(); seen=set(); risk_ids=set()
    for r in eng['reviewers']:
        if not isinstance(r,dict): raise ValueError('reviewer must be object')
        ident=r.get('id'); role=r.get('role')
        if check(nonempty(ident) and ident not in roles and nonempty(role),'Invalid/duplicate reviewer identity or role'):
            roles[ident]=role
    for r in eng['requirements']:
        if not isinstance(r,dict): raise ValueError('requirement must be object')
        ident=r.get('id'); gs=r.get('gates')
        if not check(nonempty(ident) and ident not in reqs and nonempty(r.get('text')), 'Invalid/duplicate requirement'): continue
        if not check(isinstance(gs,list) and bool(gs) and all(isinstance(g,str) and g in POLICY['gates'] for g in gs), f'{ident}: invalid gates'): continue
        reqs[ident]=r; pairs.update((ident,g) for g in gs)
    for g in POLICY['gates']: check(any(p[1]==g for p in pairs),f'No requirement mapped to gate {g}')
    for r in eng['risks']:
        if not isinstance(r,dict): raise ValueError('risk must be object')
        ident=r.get('id'); severity=r.get('severity'); status=r.get('status')
        if check(nonempty(ident) and ident not in risk_ids and nonempty(r.get('owner')) and nonempty(r.get('description')) and severity in ['critical','high','medium','low'] and status in ['open','closed'], 'Invalid/duplicate risk record'):
            risk_ids.add(ident)
            check(not (severity in ('critical','high') and status=='open'),f'Open blocking risk {ident}: {r.get("description")}')
            if status=='closed': check(nonempty(r.get('resolution_reference')),f'Closed risk {ident} lacks resolution reference')
    coverage=set(); artifact_root=(folder/'artifacts').resolve()
    check(artifact_root == folder/'artifacts' and artifact_root.is_dir(),'Artifacts directory missing or symlinked')
    for r in evidence:
        if not isinstance(r,dict): raise ValueError('evidence must be object')
        start=len(errors); ident=r.get('id'); pair=(r.get('requirement_id'),r.get('gate')); kind=r.get('kind')
        if not check(nonempty(ident) and ident not in seen,'Invalid/duplicate evidence ID'): continue
        seen.add(ident)
        if not check(pair in pairs,f'{ident}: unknown requirement/gate'): continue
        pol=POLICY['gates'][pair[1]]
        if not check(isinstance(kind,str) and kind in pol['kinds'],f'{ident}: invalid evidence kind for gate'): continue
        check(r.get('scope')==eng.get('scope') and nonempty(r.get('scope')),f'{ident}: scope mismatch')
        reviewer=r.get('reviewer'); producer=r.get('producer')
        check(nonempty(reviewer) and roles.get(reviewer)==pol['role'] and nonempty(producer) and reviewer!=producer,f'{ident}: missing/incorrect/ non-independent reviewer')
        check(valid_date(r.get('reviewed_on')),f'{ident}: invalid review date')
        check(r.get('result')=='pass',f'{ident}: evidence result is not pass')
        rel=r.get('artifact')
        if check(nonempty(rel) and not Path(rel).is_absolute(),f'{ident}: invalid artifact path'):
            file=(folder/rel).resolve()
            if check(file.is_relative_to(artifact_root) and artifact_root==folder/'artifacts' and file.is_file(),f'{ident}: artifact missing or escapes artifacts directory'):
                check(file.stat().st_size>0 and sha(file)==r.get('sha256'),f'{ident}: empty artifact or checksum mismatch')
        source=r.get('source')
        if check(isinstance(source,dict) and all(nonempty(source.get(f)) for f in SOURCE_FIELDS[kind]),f'{ident}: incomplete {kind} provenance'):
            if kind=='official-doc':
                url=urlparse(source['url']); check(url.scheme=='https' and bool(url.netloc) and not url.username and not url.password and valid_date(source['checked_on']),f'{ident}: invalid official-doc URL/date')
        if len(errors)==start: coverage.add((*pair,kind))
    for req,g in sorted(pairs):
        for kind in POLICY['gates'][g]['kinds']:
            check((req,g,kind) in coverage,f'{req}/{g}: missing valid {kind} evidence')
    stamp=digest(folder)
    approval_valid=False
    for a in approvals:
        if not isinstance(a,dict): raise ValueError('approval must be object')
        role=POLICY['approval_role']; reviewer=a.get('reviewer')
        if a.get('role')==role and nonempty(reviewer) and roles.get(reviewer)==role and a.get('decision')=='approve' and a.get('digest')==stamp and valid_date(a.get('date')) and nonempty(a.get('reference')):
            approval_valid=True
        elif a.get('role')==role:
            errors.append('Invalid, rejected or stale principal approval record')
    check(approval_valid,'Missing current principal architect approval attestation')
    return dict(status='BLOCKED' if errors else 'RECORDS_PASS',errors=errors,digest=stamp,coverage_count=len(coverage),required_count=sum(len(POLICY['gates'][g]['kinds']) for _,g in pairs),notice='Structural checks only. No verification of identity, truth, actual approval, or production readiness.')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=['init','plan','validate','digest'])
    parser.add_argument('folder',type=Path)
    parser.add_argument('--id',default='new-engagement')
    args=parser.parse_args()
    try:
        if args.command=='init': init(args.folder,args.id); return 0
        if args.command=='digest': print(digest(args.folder)); return 0
        out=plan(args.folder) if args.command=='plan' else validate(args.folder)
        print(json.dumps(out,indent=2)); return 2 if out.get('status')=='BLOCKED' else 0
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as ex:
        print(json.dumps(dict(status='BLOCKED',errors=[str(ex)])),file=sys.stderr); return 2
if __name__=='__main__': sys.exit(main())
