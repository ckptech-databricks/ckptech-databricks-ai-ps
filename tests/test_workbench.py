import copy, json, tempfile, unittest, sys, re, tomllib
from pathlib import Path
from datetime import date
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'orchestration'))
import workbench as w

class WorkbenchTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.folder=Path(self.temp.name)/'fixture'; w.init(self.folder,'synthetic-fixture')
        self.today=date.today().isoformat()
        self.eng=dict(id='test',title='Synthetic unit test ONLY',scope='synthetic local fixture',tags=['platform','ai'],requirements=[],reviewers=[],risks=[])
        self.ev=[]
        for i,(g,p) in enumerate(w.POLICY['gates'].items()):
            rid=f'R{i}'; reviewer=f'fixture-reviewer-{i}'
            self.eng['requirements'].append(dict(id=rid,text=f'Synthetic test {g}',gates=[g]))
            self.eng['reviewers'].append(dict(id=reviewer,role=p['role']))
            for kind in p['kinds']:
                ident=f'E{i}-{kind}'; path=self.folder/'artifacts'/f'{ident}.txt'; path.write_text('Synthetic test fixture only; NOT real evidence')
                source={f:'synthetic fixture' for f in w.SOURCE_FIELDS[kind]}
                if kind=='official-doc': source.update(url='https://example.invalid/fixture',checked_on=self.today)
                self.ev.append(dict(id=ident,requirement_id=rid,gate=g,kind=kind,scope=self.eng['scope'],artifact=str(path.relative_to(self.folder)),sha256=w.sha(path),producer='fixture-producer',reviewer=reviewer,reviewed_on=self.today,result='pass',source=source))
        self.eng['reviewers'].append(dict(id='fixture-principal',role='principal-architect'))
        self.save()
    def save(self,approve=True):
        w.dump(self.folder/'engagement.json',self.eng); w.dump(self.folder/'evidence.json',self.ev)
        w.dump(self.folder/'approvals.json',[dict(role='principal-architect',reviewer='fixture-principal',date=self.today,digest=w.digest(self.folder),decision='approve',reference='SYNTHETIC FIXTURE ONLY')] if approve else [])
    def blocked(self,fragment):
        out=w.validate(self.folder); self.assertEqual(out['status'],'BLOCKED'); self.assertTrue(any(fragment in s for s in out['errors']),out)
    def test_complete_synthetic_records(self): self.assertEqual(w.validate(self.folder)['status'],'RECORDS_PASS')
    def test_missing_evidence(self): self.ev.pop(); self.save(); self.blocked('missing valid')
    def test_failed_evidence(self): self.ev[0]['result']='fail'; self.save(); self.blocked('not pass')
    def test_ai_only_evidence(self): self.ev[0]['kind']='ai-output'; self.save(); self.blocked('invalid evidence kind')
    def test_self_review(self): self.ev[0]['producer']=self.ev[0]['reviewer']; self.save(); self.blocked('non-independent')
    def test_wrong_role(self): self.ev[0]['reviewer']='fixture-principal'; self.save(); self.blocked('incorrect')
    def test_scope_change(self): self.ev[0]['scope']='different scope'; self.save(); self.blocked('scope mismatch')
    def test_tampered_artifact(self): (self.folder/self.ev[0]['artifact']).write_text('changed'); self.blocked('checksum mismatch')
    def test_path_escape(self): self.ev[0]['artifact']='../outside.txt'; self.save(); self.blocked('escapes')
    def test_no_approval(self): self.save(False); self.blocked('Missing current principal')
    def test_stale_approval(self): self.eng['title']='changed'; w.dump(self.folder/'engagement.json',self.eng); self.blocked('stale')
    def test_high_risk(self): self.eng['risks']=[dict(id='K1',severity='high',status='open',owner='fixture',description='unverified')]; self.save(); self.blocked('Open blocking risk')
    def test_gate_coverage(self): self.eng['requirements'].pop(); self.save(); self.blocked('No requirement mapped')
    def test_future_date(self): self.ev[0]['reviewed_on']='9999-01-01'; self.save(); self.blocked('invalid review date')
    def test_duplicate_evidence(self): self.ev.append(copy.deepcopy(self.ev[0])); self.save(); self.blocked('duplicate evidence')
    def test_plan_routes(self):
        out=w.plan(self.folder); names=[t['skill'] for t in out['task_packets']]; self.assertIn('enterprise-ai-architect',names); self.assertNotIn('migration-strategy-advisor',names); self.assertLess(names.index('architecture-red-team'),names.index('evidence-validation')); self.assertLess(names.index('evidence-validation'),names.index('executive-communication-advisor'))
    def test_utility_is_blocked(self): self.assertEqual(w.validate(ROOT/'examples/utility')['status'],'BLOCKED')
    def test_skill_packages(self):
        files=list((ROOT/'.agents/skills').glob('*/SKILL.md'))
        routes=json.loads((ROOT/'knowledge-base/routing.json').read_text())
        self.assertEqual({p.parent.name for p in files},set(routes['skills']))
        for p in files:
            s=p.read_text(); self.assertTrue(s.startswith(f'---\nname: {p.parent.name}\ndescription:')); self.assertIn('\n---\n',s)
            for ref in re.findall(r'\]\(([^)]+)\)',s):
                if not ref.startswith('http'): self.assertTrue((p.parent/ref).is_file(),ref)
    def test_agent_configs(self):
        files=list((ROOT/'.codex/agents').glob('*.toml')); self.assertEqual(len(files),8)
        for p in files:
            c=tomllib.loads(p.read_text()); self.assertEqual(c['name'],p.stem); self.assertIn('read-only',c['developer_instructions']); self.assertNotIn('sandbox_mode',c)
if __name__=='__main__': unittest.main()
