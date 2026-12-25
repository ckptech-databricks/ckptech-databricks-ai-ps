"""Synthetic reviewer fixtures only; never actual learner proficiency."""
import copy, hashlib, importlib.util, tempfile, unittest, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/"competency-assessment"
spec=importlib.util.spec_from_file_location("assessment",MODULE/"assessment.py")
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
NS={"m":"http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
class CompetencyTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.folder=Path(self.tmp.name)
        self.b=a.template("fixture candidate","unassisted","baseline")
    def artifact(self,kind):
        p=self.folder/(kind+".txt");p.write_text("Synthetic scoring fixture "+kind,encoding="utf-8")
        return dict(path=p.name,sha256=a.sha(p),kind=kind,excerpt="Synthetic scoring fixture")
    def reviewed(self,b=None,i=0,lvl=2,kinds=("response",)):
        if b is None:b=self.b
        b.update(reviewer="fixture reviewer",independent=True,reviewed_at="2020-01-01T00:00:00+00:00",conditions="synthetic test conditions only")
        x=b["entries"][i]
        x.update(status="REVIEWED",level=lvl,dimensions={k:2 for k in a.rubric()["dimensions"]},critical={k:True for k in a.rubric()["critical"]},rationale="synthetic test rationale",assistance="fixture assistance" if b["mode"]=="assisted" else "",artifacts=[self.artifact(k) for k in kinds])
        return x
    def report(self,b=None):return a.assess(self.b if b is None else b,self.folder)
    def test_exact_original_matrix(self):
        c=a.check();self.assertEqual(len(c),32);self.assertEqual(sum(x["hours"] for x in c),180)
        self.assertEqual({x["week"] for x in c},set(range(1,13)))
    def test_empty_baseline(self):
        r=self.report();self.assertEqual(r["not_assessed"],32);self.assertEqual(r["reviewed"],0)
        self.assertTrue(all(x["level"] is None and x["gap"] is None for x in r["rows"]))
        self.assertEqual(r["status"],"NO_REVIEWED_LEVELS")
    def test_l0_not_unknown(self):
        self.reviewed(lvl=0);r=self.report();self.assertEqual(r["rows"][0]["level"],0)
        self.assertEqual(r["rows"][0]["gap"],4);self.assertEqual(r["reviewed"],1)
    def test_dimension_not_level(self):
        x=self.reviewed(lvl=1);x["dimensions"]={k:4 for k in x["dimensions"]}
        self.assertEqual(self.report()["rows"][0]["level"],1)
    def test_target_met(self):
        self.reviewed(i=3,lvl=2);r=self.report()
        self.assertEqual(r["rows"][3]["status"],"TARGET_MET");self.assertEqual(r["target_met"],1)
    def test_l3_experiment_required(self):
        self.reviewed(lvl=3)
        with self.assertRaises(ValueError):self.report()
    def test_l3_observed_experiment(self):
        self.reviewed(lvl=3,kinds=("response","experiment"))
        self.assertEqual(self.report()["rows"][0]["level"],3)
    def test_l4_defense_and_repeat(self):
        self.reviewed(lvl=4,kinds=("response","experiment","defense"))
        with self.assertRaises(ValueError):self.report()
        self.b["entries"][0]["artifacts"].append(self.artifact("repeat_decision"))
        self.assertEqual(self.report()["rows"][0]["level"],4)
    def test_duplicate_artifact_not_repeat(self):
        x=self.reviewed(lvl=4,kinds=("response","experiment","defense"))
        dup=dict(x["artifacts"][-1],kind="repeat_decision");x["artifacts"].append(dup)
        with self.assertRaises(ValueError):self.report()
    def test_assisted_ai_trace_required(self):
        self.b=a.template("fixture candidate","assisted","baseline")
        x=self.reviewed(i=2,lvl=3,kinds=("response","experiment"))
        with self.assertRaises(ValueError):self.report()
        x["artifacts"].append(self.artifact("ai_trace"))
        self.assertEqual(self.report()["rows"][2]["level"],3)
    def test_unassisted_ai_trace_rejected(self):
        self.reviewed(kinds=("response","ai_trace"))
        with self.assertRaises(ValueError):self.report()
    def test_assisted_assistance_required(self):
        self.b=a.template("fixture candidate","assisted","baseline")
        x=self.reviewed();x["assistance"]=""
        with self.assertRaises(ValueError):self.report()
    def test_critical_overrides_level(self):
        x=self.reviewed(lvl=4);x["critical"]["no_unsafe_action"]=False
        r=self.report();self.assertEqual(r["rows"][0]["status"],"BLOCKED")
        self.assertIsNone(r["rows"][0]["level"]);self.assertIsNone(r["rows"][0]["gap"])
        self.assertEqual(r["recommendations"][0]["id"],"C01")
    def test_partial_coverage(self):
        self.reviewed();r=self.report();self.assertEqual(r["coverage_pct"],100/32)
        self.assertEqual(r["gap_count"],1);self.assertEqual(r["not_assessed"],31)
    def test_unassessed_with_level_rejected(self):
        self.b["entries"][0]["level"]=0
        with self.assertRaises(ValueError):self.report()
    def test_self_review(self):
        self.reviewed();self.b["reviewer"]=" FIXTURE CANDIDATE "
        with self.assertRaises(ValueError):self.report()
    def test_independence_required(self):
        self.reviewed();self.b["independent"]=False
        with self.assertRaises(ValueError):self.report()
    def test_review_future(self):
        self.reviewed();self.b["reviewed_at"]="2999-01-01T00:00:00+00:00"
        with self.assertRaises(ValueError):self.report()
    def test_hash_tamper(self):
        self.reviewed();(self.folder/"response.txt").write_text("changed")
        with self.assertRaises(ValueError):self.report()
    def test_excerpt_mismatch(self):
        x=self.reviewed();x["artifacts"][0]["excerpt"]="not present"
        with self.assertRaises(ValueError):self.report()
    def test_traversal_rejected(self):
        x=self.reviewed();x["artifacts"][0]["path"]="../response.txt"
        with self.assertRaises(ValueError):self.report()
    def test_wrong_catalog(self):
        self.b["catalog_hash"]="wrong"
        with self.assertRaises(ValueError):self.report()
    def test_duplicate_competency(self):
        self.b["entries"][1]["id"]="C01"
        with self.assertRaises(ValueError):self.report()
    def test_boolean_level(self):
        self.reviewed(lvl=True)
        with self.assertRaises(ValueError):self.report()
    def test_missing_critical(self):
        x=self.reviewed();del x["critical"]["no_fabricated_evidence"]
        with self.assertRaises(ValueError):self.report()
    def test_progress_no_imputation(self):
        self.reviewed(lvl=1);first=self.report()
        b=a.template("fixture candidate","unassisted","current");self.reviewed(b,lvl=2)
        b["reviewed_at"]="2020-01-02T00:00:00+00:00"
        x=a.compare(first,self.report(b),"progress")
        self.assertEqual(x["jointly_reviewed"],1);self.assertEqual(x["higher"],1)
        self.assertIsNone(x["rows"][1]["difference"])
    def test_progress_chronology(self):
        self.reviewed();first=self.report();b=copy.deepcopy(self.b);b["phase"]="current"
        with self.assertRaises(ValueError):a.compare(first,self.report(b),"progress")
    def test_compare_separate_modes(self):
        self.reviewed(lvl=1);u=self.report()
        b=a.template("fixture candidate","assisted","baseline");self.reviewed(b,lvl=2)
        x=a.compare(u,self.report(b),"modes");self.assertEqual(x["jointly_reviewed"],1)
        self.assertEqual(x["rows"][0]["difference"],1)
    def test_compare_candidate_mismatch(self):
        first=self.report();b=a.template("other","assisted","baseline")
        with self.assertRaises(ValueError):a.compare(first,self.report(b),"modes")
    def test_private_path(self):
        with self.assertRaises(ValueError):a.private(ROOT/"public.json")
    def test_no_output_overwrite(self):
        p=self.folder/"out.json";a.emit({"fixture":1},p)
        with self.assertRaises(FileExistsError):a.emit({"fixture":2},p)
    def test_workbook_bytes_structure_and_blank_dashboard(self):
        p=MODULE/"models/workbench-v3.8-competency-tracker.xlsx"
        self.assertEqual(a.sha(p),"de0066284a27f7c134e3eb57b6e9e87e6165da752b5c6a82276f6265f72d6c31")
        with zipfile.ZipFile(p) as z:
            self.assertIsNone(z.testzip())
            w=ET.fromstring(z.read("xl/workbook.xml"))
            self.assertEqual([x.attrib["name"] for x in w.findall("m:sheets/m:sheet",NS)],["Guide","Dashboard","Unassisted","AI Assisted","History","Challenge Map"])
            for n in z.namelist():
                if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
                    t=ET.fromstring(z.read(n))
                    self.assertFalse(any(c.attrib.get("t")=="e" for c in t.findall(".//m:c",NS)),n)
            def cell(num,addr):
                t=ET.fromstring(z.read(f"xl/worksheets/sheet{num}.xml"))
                return t.find(f".//m:c[@r='{addr}']",NS)
            for col in ("B","C"):
                for row,value in [(4,32),(5,0),(6,0),(7,0),(8,0),(9,0),(10,32),(11,0),(12,0),(13,0)]:
                    x=cell(2,f"{col}{row}");self.assertIsNotNone(x.find("m:f",NS))
                    self.assertEqual(float(x.findtext("m:v",None,NS)),value)
            for n in (3,4):
                for i,c in enumerate(a.catalog(),5):
                    self.assertEqual(cell(n,f"A{i}").findtext("m:v",None,NS),c["id"])
                    self.assertEqual(int(cell(n,f"E{i}").findtext("m:v",None,NS)),c["target"])
                    for col in ("F","G","H","I","J","K"):
                        x=cell(n,f"{col}{i}")
                        self.assertTrue(x is None or x.findtext("m:v",None,NS) in (None,""))
            self.assertEqual(int(cell(6,"E36").findtext("m:v",None,NS)),180)
if __name__=="__main__":unittest.main()
