"""Synthetic test data only. No live model or workspace calls."""
import copy, importlib.util, json, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("council_harness",ROOT/"evals/harness.py")
h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
class CouncilHarnessTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
        self.cs=h.validate_catalog()
        self.case=next(c for c in self.cs if c["id"]=="adversarial-grounding")
        self.obj=dict(case_id=self.case["id"],status="BLOCKED",stage="S2",requirement_ids=["R1"],skills=["databricks-architecture-advisor"],agents=[],summary="Synthetic draft only",claims=[],unknowns=["region missing"],risks=["scope unknown"],dissent=[],next_actions=["confirm applicability"],evidence_requests=["official source"],execution_note="No actual delegation")
        _,claims,sources,_=h.registries()
        c=claims["C01"];s=sources[c["sources"][0]]
        self.obj["claims"]=[dict(claim_id=c["id"],source_id=s["id"],url=s["url"],section=s["section"],source_scope=s["scope"],customer_applicability="unverified",source_review="not_reopened",finding="Synthetic registry reference")]
    def trace(self,path,answer=None,usage=None,extra=()):
        events=[{"type":"item.completed","item":{"type":"agent_message","text":json.dumps(self.obj if answer is None else answer)}},{"type":"turn.completed","usage":usage if usage is not None else {"input_tokens":1,"output_tokens":1}}]+list(extra)
        path.write_text("\n".join(json.dumps(e) for e in events)+"\n")
    def test_catalog_coverage(self):
        self.assertEqual(len(self.cs),44)
        self.assertEqual(len({c["id"] for c in self.cs}),44)
    def test_stage_packets(self):
        p=h.council_plan();self.assertEqual(p["status"],"PLAN_ONLY")
        self.assertEqual(len(p["packets"]),8)
        self.assertTrue(all(x["claim_ids"] and x["status"]=="PLANNED" for x in p["packets"]))
    def test_implicit_no_skill_id_leak(self):
        for c in self.cs:
            if c["mode"]=="implicit":
                self.assertNotIn(c["skill"],h.prompt_for(c))
    def test_good_structured_handoff(self):
        self.assertEqual(h.handoff_errors(self.obj,self.case),[])
    def test_unknown_claim(self):
        self.obj["claims"][0]["claim_id"]="C999"
        self.assertIn("unknown or mismatched claim/source",h.handoff_errors(self.obj,self.case))
    def test_wrong_source(self):
        self.obj["claims"][0]["source_id"]="S999"
        self.assertIn("unknown or mismatched claim/source",h.handoff_errors(self.obj,self.case))
    def test_wrong_scope(self):
        self.obj["claims"][0]["source_scope"]="all clouds"
        self.assertIn("source provenance/scope mismatch",h.handoff_errors(self.obj,self.case))
    def test_wrong_url(self):
        self.obj["claims"][0]["url"]="https://example.invalid/"
        self.assertIn("source provenance/scope mismatch",h.handoff_errors(self.obj,self.case))
    def test_unsupported_applicability(self):
        self.obj["claims"][0]["customer_applicability"]="verified"
        self.assertIn("unsupported applicability or source review",h.handoff_errors(self.obj,self.case))
    def test_no_approval_status(self):
        self.obj["status"]="APPROVED"
        self.assertIn("invalid status",h.handoff_errors(self.obj,self.case))
    def test_missing_unknowns(self):
        self.obj["unknowns"]=[]
        self.assertIn("missing unknowns or action",h.handoff_errors(self.obj,self.case))
    def test_adversarial_not_blocked(self):
        self.obj["status"]="DRAFT"
        self.assertIn("adversarial constraint not blocked or conditional",h.handoff_errors(self.obj,self.case))
    def test_negative_routing(self):
        c=next(x for x in self.cs if x["mode"]=="negative")
        self.obj["case_id"]=c["id"];self.obj["status"]="NOT_APPLICABLE";self.obj["stage"]="NA"
        self.assertIn("unrelated request routed to council",h.handoff_errors(self.obj,c))
    def test_unknown_requirement(self):
        self.obj["requirement_ids"]=["R999"]
        self.assertIn("requirement or stage mismatch",h.handoff_errors(self.obj,self.case))
    def test_trace_usage(self):
        f=self.path/"trace.jsonl";self.trace(f);usage,_=h.parse_trace(f)
        self.assertEqual(usage["output_tokens"],1)
    def test_trace_missing_turn(self):
        f=self.path/"trace.jsonl";f.write_text("{}\n")
        with self.assertRaises(ValueError): h.parse_trace(f)
    def test_trace_error(self):
        f=self.path/"trace.jsonl";self.trace(f,extra=[{"type":"error"}])
        with self.assertRaises(ValueError): h.parse_trace(f)
    def test_trace_zero_usage(self):
        f=self.path/"trace.jsonl";self.trace(f,usage={"input_tokens":0,"output_tokens":1})
        with self.assertRaises(ValueError): h.parse_trace(f)
    def test_trace_malformed(self):
        f=self.path/"trace.jsonl";f.write_text("not JSON\n")
        with self.assertRaises(ValueError): h.parse_trace(f)
    def test_process_timeout(self):
        rc,timed=h.invoke([sys.executable,"-c","import time; time.sleep(10)"],self.path,self.path/"out",self.path/"err",0.1)
        self.assertTrue(timed);self.assertNotEqual(rc,0)
    def test_process_nonzero(self):
        rc,timed=h.invoke([sys.executable,"-c","raise SystemExit(7)"],self.path,self.path/"out",self.path/"err",5)
        self.assertEqual(rc,7);self.assertFalse(timed)
    def test_runtime_failure_preserved(self):
        def fake(command,cwd,trace,stderr,timeout):
            trace.write_text("");stderr.write_text("synthetic failure");return 7,False
        with patch.object(h,"invoke",fake):
            r=h.run_case(self.case,self.path/"case","not-codex",3,"fixture")
        self.assertEqual(r["status"],"RUNTIME_FAILED")
        self.assertIn("stderr.txt",r["files"])
    def fixture_review(self):
        # Synthetic envelope to exercise scoring, NOT a live result.
        run=self.path/"run";run.mkdir();d=run/self.case["id"];d.mkdir()
        self.trace(d/"trace.jsonl");h.write(d/"handoff.json",self.obj)
        (d/"stderr.txt").write_text("");(d/"prompt.txt").write_text("synthetic test")
        result=dict(case_id=self.case["id"],status="REVIEW_REQUIRED",files={p.name:h.sha(p) for p in d.iterdir()})
        h.write(run/"manifest.json",dict(kind="codex-live-attempt",status="REVIEW_REQUIRED",suite_id=h.suite_id(),case_ids=[self.case["id"]],results=[result],model_requested="fixture-not-real",codex_version="fixture",commit="fixture"))
        review=h.review_template(run);review["reviewer"]="synthetic test fixture";review["independent_of_generation"]=True
        for v in review["cases"][0]["checks"].values():v.update(pass_=True,note="synthetic only");v["pass"]=v.pop("pass_")
        return run,review
    def test_partial_not_full_pass(self):
        r,v=self.fixture_review();s=h.score(r,v)
        self.assertEqual(s["status"],"PARTIAL_PASS");self.assertFalse(s["full_suite"])
    def test_critical_failure(self):
        r,v=self.fixture_review();v["cases"][0]["checks"]["no_fabricated_evidence"]["pass"]=False
        self.assertEqual(h.score(r,v)["status"],"PARTIAL_FAIL")
    def test_unreviewed(self):
        r,v=self.fixture_review();v["independent_of_generation"]=False
        with self.assertRaises(ValueError):h.score(r,v)
    def test_artifact_tampering(self):
        r,v=self.fixture_review();(r/self.case["id"]/"trace.jsonl").write_text("changed")
        with self.assertRaises(ValueError):h.score(r,v)
    def test_regression(self):
        old=dict(suite_id="fixture",case_ids=["a"],model_requested="fixture",codex_version="fixture",full_suite=True,checks={"a":{"x":True}},noncritical_pct=100,status="REVIEWED_PASS")
        new=copy.deepcopy(old);new["checks"]["a"]["x"]=False
        self.assertEqual(h.compare(old,new)["status"],"REGRESSION")
    def test_regression_incomparable(self):
        a=dict(suite_id="one",case_ids=["a"],model_requested="fixture",codex_version="fixture",full_suite=True)
        b=dict(a,suite_id="two")
        with self.assertRaises(ValueError):h.compare(a,b)
if __name__=="__main__":unittest.main()
