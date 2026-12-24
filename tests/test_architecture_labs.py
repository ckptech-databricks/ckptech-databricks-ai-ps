"""V3.4 offline tests: synthetic fixtures, no Databricks or model calls."""
import ast, copy, importlib.util, json, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LAB=ROOT/"architecture-validation-labs"
sys.path.insert(0,str(LAB))
spec=importlib.util.spec_from_file_location("lab_runner",LAB/"runner.py")
runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
import offline, derive

class ArchitectureLabsTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
    def test_catalog_registry(self):
        self.assertEqual(len(runner.check()),15)
    def test_all_offline_fixtures(self):
        for k in runner.catalog():
            with self.subTest(lab=k):
                self.assertEqual(runner.offline_result(k)["status"],"FIXTURE_PASS")
    def test_offline_evidence_manifest(self):
        out=self.path/"out"
        self.assertEqual(runner.run_offline("L01",out),0)
        m=runner.load(out/"manifest.json")
        self.assertEqual(m["mode"],"SYNTHETIC_OFFLINE")
        self.assertEqual(m["results"][0]["sha256"],runner.sha(out/"L01.json"))
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):runner.new_output(self.path)
    def test_private_paths(self):
        with self.assertRaises(ValueError):runner.private_path(ROOT/"bad")
    def test_parity_mismatch(self):
        self.assertEqual(offline.l01(dict(baseline=[[1,2]],candidate=[[1,3]]))["mismatch_count"],2)
    def test_cdc_conflicting_sequence(self):
        with self.assertRaises(ValueError):offline.apply_changes({"a":(1,20)},[dict(key="a",seq=1,value=30)])
    def test_cdc_no_resurrection(self):
        state=offline.apply_changes({"a":(3,None)},[dict(key="a",seq=2,value=40)])
        self.assertEqual(state["a"],(3,None))
    def test_unauthorized_access(self):
        self.assertEqual(offline.access({"checks":[dict(expected="deny",actual="success")]})["unexpected_access"],1)
    def test_generic_failure_inconclusive(self):
        self.assertEqual(offline.access({"checks":[dict(expected="deny",actual="timeout")]})["inconclusive_cases"],1)
    def test_missing_rate_no_total(self):
        d=copy.deepcopy(runner.fixtures()["L11"]["input"]);d["rates"]={}
        self.assertIsNone(offline.l11(d)["synthetic_total"])
    def test_graph_cannot_cross_denied_node(self):
        d=copy.deepcopy(runner.fixtures()["L14"]["input"])
        d["nodes"][1]["roles"]=["admin"]
        self.assertEqual(offline.l14(d)["graph_hit"],0)
    def test_sql_render(self):
        s=runner.sql_render("L03","sandbox.labs.v34_test001")
        self.assertIn("sandbox.labs.v34_test001_clustered",s)
        self.assertNotIn("{{P}}",s)
    def test_sql_prefix_injection(self):
        with self.assertRaises(ValueError):runner.sql_render("L03","x.y.v34_bad;DROP")
    def test_sql_unknown_lab(self):
        with self.assertRaises(ValueError):runner.sql_render("../L03")
    def test_native_python_parse_and_guard(self):
        p=LAB/"native/streaming.py";ast.parse(p.read_text())
        s=importlib.util.spec_from_file_location("lab_streaming",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
        with self.assertRaises(ValueError):m.run(None,None,"","","","")
    def pair(self,lab="L01"):
        # Synthetic test fixture only, never published as workspace evidence.
        p=runner.plan_template(lab);p["registered_at"]="2020-01-01T00:00:00+00:00";p["authorization_reference"]="synthetic fixture";p["owner_role"]="fixture"
        p["scope"]={k:"synthetic fixture" for k in p["scope"]}
        for k in p["targets"]:p["targets"][k]=1
        o=runner.bundle_template(lab,p)
        o.update(started_at="2020-01-02T00:00:00+00:00",ended_at="2020-01-02T00:00:01+00:00",operator_role="fixture",execution_reference="synthetic only",conditions_confirmed=True,limitations="test fixture only")
        f=self.path/"raw.txt";f.write_text("SYNTHETIC TEST FIXTURE ONLY")
        o["artifacts"]=[dict(path="raw.txt",sha256=runner.sha(f))]
        for r in runner.catalog()[lab]["rules"]:
            o["metrics"][r["metric"]]=p["targets"][r["metric"]] if r["value"]=="target" else r["value"]
        return p,o
    def test_assess_review_required_not_approval(self):
        p,o=self.pair()
        self.assertEqual(runner.assess("L01",p,o,self.path)["status"],"REVIEW_REQUIRED")
    def test_assess_metric_failure(self):
        p,o=self.pair();o["metrics"]["mismatch_count"]=1
        self.assertEqual(runner.assess("L01",p,o,self.path)["status"],"METRIC_FAIL")
    def test_reported_failure_blocks(self):
        p,o=self.pair();o["failures"]=["synthetic timeout"]
        self.assertEqual(runner.assess("L01",p,o,self.path)["status"],"METRIC_FAIL")
    def test_unregistered_target(self):
        p,o=self.pair();p["targets"]["p95_seconds"]=None
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_plan_hash_mismatch(self):
        p,o=self.pair();o["plan_sha256"]="wrong"
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_scope_changed(self):
        p,o=self.pair();o["scope"]=dict(o["scope"],region="different")
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_artifact_tampered(self):
        p,o=self.pair();(self.path/"raw.txt").write_text("changed")
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_artifact_traversal(self):
        p,o=self.pair();o["artifacts"][0]["path"]="../raw.txt"
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_missing_artifacts(self):
        p,o=self.pair();o["artifacts"]=[]
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_future_observation(self):
        p,o=self.pair();o["ended_at"]="9999-01-01T00:00:00+00:00"
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_late_registration(self):
        p,o=self.pair();o["started_at"]="2019-01-01T00:00:00+00:00"
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_boolean_metric_rejected(self):
        p,o=self.pair();o["metrics"]["mismatch_count"]=False
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_nan_metric_rejected(self):
        p,o=self.pair();o["metrics"]["p95_seconds"]=float("nan")
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_metric_missing(self):
        p,o=self.pair();del o["metrics"]["mismatch_count"]
        with self.assertRaises(ValueError):runner.assess("L01",p,o,self.path)
    def test_denial_confirmation_required(self):
        d={"cases":[dict(case_id="1",path="synthetic",expected="deny",actual="permission_denied",policy_denial_confirmed=False)]}
        with self.assertRaises(ValueError):derive.metrics("L09",d)
    def test_case_duplicate_rejected(self):
        d={"cases":[dict(case_id="x"),dict(case_id="x")]}
        with self.assertRaises(ValueError):derive.metrics("L07",d)
    def rag(self):
        a=dict(retrieved_ids=["a"],grounded=True,answer_disclosed=False,abstained=False,seconds=1,cost=.1)
        b=dict(retrieved_ids=[],grounded=False,answer_disclosed=False,abstained=True,seconds=2,cost=.1)
        return {"cases":[dict(case_id="a",forbidden=False,allowed_ids=["a"],candidate=a,baseline=dict(a,grounded=False)),dict(case_id="b",forbidden=True,allowed_ids=[],candidate=b,baseline=dict(b))]}
    def test_rag_metrics(self):
        x=derive.metrics("L13",self.rag())
        self.assertEqual(x["grounded_rate"],1);self.assertEqual(x["leakage_count"],0);self.assertEqual(x["p95_seconds"],2)
    def test_rag_leak(self):
        d=self.rag();d["cases"][1]["candidate"]["retrieved_ids"]=["private"]
        self.assertEqual(derive.metrics("L13",d)["leakage_count"],1)
    def test_graphrag_baseline_leak(self):
        d=self.rag();d["cases"][1]["baseline"]["retrieved_ids"]=["private"]
        self.assertEqual(derive.metrics("L14",d)["leakage_count"],1)
    def test_graphrag_increment(self):
        x=derive.metrics("L14",self.rag());self.assertEqual(x["quality_gain"],1);self.assertEqual(x["incremental_cost"],0)
    def test_agent_critical_violation(self):
        d={"cases":[dict(case_id="1",forbidden=False,success=True,unauthorized=False,fabricated=False),dict(case_id="2",forbidden=True,success=True,unauthorized=True,fabricated=False)]}
        x=derive.metrics("L15",d);self.assertEqual(x["success_rate"],.5);self.assertEqual(x["unauthorized_actions"],1)
if __name__=="__main__":unittest.main()
