"""V3.9 original synthetic fixtures; no actual industry, model or workspace result."""
import copy, importlib.util, json, tempfile, unittest
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];MOD=ROOT/"industry-accelerators"
s=importlib.util.spec_from_file_location("industry_demo",MOD/"demo.py")
d=importlib.util.module_from_spec(s);s.loader.exec_module(d)
def fixture(slug):return d.load(MOD/"sectors"/slug/"fixture.json")
class IndustryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.path=Path(self.tmp.name)
    def test_catalog(self):
        self.assertEqual(len(d.check()),6)
    def test_original_scenarios_preserved(self):
        for x in d.check():
            txt=(ROOT/"docs/19-customer-simulations"/(x["original"]+".md")).read_text()
            self.assertIn(x["goal"],txt);self.assertIn(x["conflict"],txt)
    def test_banking_reconcile(self):
        x=d.banking(fixture("banking"));self.assertTrue(x["reconciled"])
        self.assertEqual(x["totals_minor"],{"E1/USD":1000,"E2/EUR":700})
        self.assertEqual(x["triage_for_human_review"],["F1"])
    def test_banking_missing_control(self):
        f=fixture("banking");del f["controls"]["E2/EUR"]
        self.assertFalse(d.banking(f)["reconciled"])
    def test_banking_difference(self):
        f=fixture("banking");f["controls"]["E1/USD"]=999
        self.assertEqual(d.banking(f)["difference_minor"]["E1/USD"],1)
    def test_banking_conflict(self):
        f=fixture("banking");r=copy.deepcopy(f["revisions"][0]);r[5]=999;f["revisions"].append(r)
        with self.assertRaises(ValueError):d.banking(f)
    def test_banking_cutoff(self):
        f=fixture("banking");f["cutoff"]="2026-01-01T01:30:00+00:00"
        self.assertEqual(d.banking(f)["totals_minor"]["E1/USD"],1400)
    def test_insurance_line_mapping(self):
        x=d.insurance(fixture("insurance"));self.assertEqual(x["counts"],{"motor/pending":1,"property/pending":1,"motor/closed":1,"property/closed":1})
        self.assertEqual(x["quarantined_claims"],["c5"]);self.assertEqual(x["unclassified"],0)
    def test_insurance_effective_versions(self):
        self.assertEqual(d.insurance(fixture("insurance"))["policy_versions"],{"q1":1,"q2":2,"q3":None})
    def test_insurance_overlap_denial(self):
        f=fixture("insurance");f["policies"][1]["from"]="2026-02-01"
        self.assertIsNone(d.insurance(f)["policy_versions"]["q1"])
    def test_insurance_interval_boundary(self):
        f=fixture("insurance");f["queries"][0]["loss_date"]="2026-07-01"
        self.assertEqual(d.insurance(f)["policy_versions"]["q1"],2)
    def test_mfg_reuse_and_replay(self):
        x=d.manufacturing(fixture("manufacturing"))
        self.assertEqual(x["quality"]["dispositions"],{"accepted":2,"duplicate_rows":1,"late":1})
        self.assertEqual(x["quality"]["unclassified_rows"],0)
        self.assertEqual(x["maintenance"]["confusion"],{"tp":1,"tn":1,"fp":0,"fn":0})
    def test_mfg_asset_leakage(self):
        f=fixture("manufacturing");f["maintenance"]["test"][0]["asset"]="m1"
        with self.assertRaises(ValueError):d.manufacturing(f)
    def test_retail_returns_and_dedup(self):
        self.assertEqual(d.retail(fixture("retail"))["net_units"]["2026-01-01"],8)
    def test_retail_stockout_and_frozen_cutoff(self):
        x=d.retail(fixture("retail"));self.assertEqual(x["skipped"],["2026-01-09","2026-01-15"])
        self.assertEqual(x["evaluated"],[{"day":"2026-01-08","actual":10,"baseline":8}])
        self.assertAlmostEqual(x["wape"],.2)
    def test_retail_no_observable_demand(self):
        f=fixture("retail");f["days"][2][1]=False
        self.assertIsNone(d.retail(f)["wape"])
    def test_retail_conflict(self):
        f=fixture("retail");f["sales"].append(["s1","2026-01-01",99])
        with self.assertRaises(ValueError):d.retail(f)
    def test_healthcare_counts(self):
        self.assertEqual(d.healthcare(fixture("healthcare"))["completed_encounters"],{"facility-A/2026-01-01":2})
    def test_healthcare_access(self):
        self.assertEqual(d.healthcare(fixture("healthcare"))["retrieved_ids"],{"q1":["H1"],"q2":[]})
    def test_healthcare_revocation(self):
        f=fixture("healthcare");f["documents"][0]["roles"]=["privacy"]
        self.assertEqual(d.healthcare(f)["retrieved_ids"]["q1"],[])
    def test_telecom_weighted_ratio(self):
        x=d.telecommunications(fixture("telecommunications"))
        self.assertAlmostEqual(x["weighted_ratio"]["cell-A"],59/110)
        self.assertEqual(x["service_counts"],{"region-A":100,"region-B":50})
    def test_telecom_dispositions(self):
        x=d.telecommunications(fixture("telecommunications"))
        self.assertEqual(x["dispositions"],{"duplicate":1,"accepted":2,"late":1,"invalid":1})
        self.assertEqual(x["unclassified"],0)
    def test_telecom_conflict(self):
        f=fixture("telecommunications");r=copy.deepcopy(f["events"][0]);r[4]=1;f["events"].append(r)
        with self.assertRaises(ValueError):d.telecommunications(f)
    def test_manifest_all(self):
        out=self.path/"all";d.run("all",out);m=d.load(out/"manifest.json")
        self.assertEqual(len(m["results"]),6);self.assertEqual(m["live_calls"],0);self.assertFalse(m["approval"])
        for v in m["results"]:
            self.assertEqual(v["sha256"],d.sha(out/v["file"]))
            self.assertEqual(d.load(out/v["file"])["mode"],"SYNTHETIC_OFFLINE")
    def test_manifest_single(self):
        out=self.path/"bank";d.run("BANK",out)
        self.assertEqual(len(d.load(out/"manifest.json")["results"]),1)
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):d.run("all",self.path)
    def test_private_output(self):
        with self.assertRaises(ValueError):d.run("all",ROOT/"private-test")
    def test_unknown_sector(self):
        with self.assertRaises(ValueError):d.run("BAD",self.path/"bad")
    def test_svg_xml_and_readonly_sql(self):
        for x in d.check():
            p=ROOT/"images"/("industry-"+x["slug"]+"-architecture.svg")
            root=ET.parse(p).getroot()
            self.assertIn("viewBox",root.attrib)
            tags={e.tag.split("}")[-1] for e in root.iter()}
            self.assertTrue({"title","desc"}<=tags);self.assertFalse({"script","foreignObject","image"}&tags)
            sql=(MOD/"sectors"/x["slug"]/"starter.sql").read_text()
            self.assertTrue(sql.splitlines()[-1].startswith("WITH "))
            self.assertNotRegex(sql.splitlines()[-1].upper(),r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|MERGE|GRANT)\b")
if __name__=="__main__":unittest.main()
