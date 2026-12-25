"""Synthetic tests only. No cloud, real data, or actual AI model calls."""
import copy, importlib.util, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LAB=ROOT/"energy-utility-accelerator"
def module(name,p):
    s=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d=module("utility_demo",LAB/"demo.py")
e=module("utility_envelope",LAB/"commercial/envelope.py")
class UtilityAcceleratorTest(unittest.TestCase):
    def setUp(self):
        self.f=d.fixture();self.a=d.load(LAB/"commercial/illustrative-input.json")
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.path=Path(self.tmp.name)
    def test_catalog(self):
        self.assertEqual(len(d.check()),5)
        self.assertEqual(len(d.load(LAB/"sources.json")),12)
    def test_telemetry_reconcile(self):
        x=d.telemetry(self.f)
        self.assertEqual(x["input_rows"],7)
        self.assertEqual(x["dispositions"],dict(accepted=3,duplicate_rows=1,late=1,conflicting_rows=2))
        self.assertEqual(x["unclassified_rows"],0)
    def test_telemetry_units_separate(self):
        x=d.telemetry(self.f)["by_asset_unit"]
        self.assertEqual(x["A2/kW"],dict(count=1,sum=20))
        self.assertEqual(x["A2/degC"],dict(count=1,sum=30))
    def test_telemetry_unknown_asset(self):
        self.f["telemetry"][1]["asset"]="unknown"
        self.assertEqual(d.telemetry(self.f)["dispositions"]["invalid"],1)
    def test_telemetry_negative_lag(self):
        self.f["telemetry"][1]["arrival_utc"]="2026-01-01T00:00:00+00:00"
        self.assertEqual(d.telemetry(self.f)["dispositions"]["invalid"],1)
    def test_telemetry_nan(self):
        self.f["telemetry"][1]["value"]=float("nan")
        with self.assertRaises(ValueError):d.telemetry(self.f)
    def test_telemetry_conflict_not_last_write(self):
        x=d.telemetry(self.f)
        self.assertEqual(x["by_asset_unit"]["A1/kW"]["sum"],12)
    def test_etrm_revision_and_currency(self):
        x=d.etrm(self.f)
        self.assertEqual(x["active_ids"],["t1","t2"])
        self.assertEqual(x["cancelled_ids"],["t3"])
        self.assertEqual(x["signed_notional_by_currency"],{"USD":"600.00","EUR":"60.00"})
    def test_etrm_asof(self):
        self.f["trade_cutoff"]="2026-01-01T02:30:00+00:00"
        x=d.etrm(self.f)
        self.assertEqual(x["signed_notional_by_currency"]["USD"],"500.00")
        self.assertIn("t3",x["active_ids"])
    def test_etrm_replay(self):
        before=d.etrm(self.f);self.f["trades"]+=copy.deepcopy(self.f["trades"])
        self.assertEqual(before,d.etrm(self.f))
    def test_etrm_conflicting_revision(self):
        t=copy.deepcopy(self.f["trades"][0]);t["price"]="99";self.f["trades"].append(t)
        with self.assertRaises(ValueError):d.etrm(self.f)
    def test_etrm_decimal_nonfinite(self):
        self.f["trades"][0]["price"]="NaN"
        with self.assertRaises(ValueError):d.etrm(self.f)
    def test_maintenance_train_threshold(self):
        x=d.maintenance(self.f)
        self.assertEqual(x["fitted_threshold"],3.5)
        self.assertEqual(x["confusion"],dict(tp=2,tn=1,fp=1,fn=0))
    def test_maintenance_asset_leakage(self):
        self.f["maintenance"]["test"][0]["asset"]="M1"
        with self.assertRaises(ValueError):d.maintenance(self.f)
    def test_maintenance_time_leakage(self):
        self.f["maintenance"]["train"][0]["label_observed_utc"]="2026-01-20T00:00:00+00:00"
        with self.assertRaises(ValueError):d.maintenance(self.f)
    def test_maintenance_future_label(self):
        self.f["maintenance"]["test"][0]["label_observed_utc"]="2026-01-01T00:00:00+00:00"
        with self.assertRaises(ValueError):d.maintenance(self.f)
    def test_lexical_role(self):
        self.assertEqual(d.lexical(self.f,"operator","pump"),["D1"])
        self.assertEqual(d.lexical(self.f,"unknown","pump"),[])
    def test_graph_authorized_path(self):
        self.assertEqual(d.graph(self.f,"operator","pump"),{"D2":["g1","g2"]})
    def test_graph_edge_denied(self):
        self.assertNotIn("D4",d.graph(self.f,"operator","pump"))
        self.assertIn("D4",d.graph(self.f,"engineer","pump"))
    def test_graph_node_denied(self):
        self.assertNotIn("D3",d.graph(self.f,"operator","pump"))
    def test_graph_document_denied(self):
        self.f["documents"][1]["roles"]=["engineer"]
        self.assertNotIn("D2",d.graph(self.f,"operator","pump"))
    def test_graph_unknown_role(self):
        self.assertEqual(d.graph(self.f,"unknown","pump"),{})
    def test_graph_hop_limit(self):
        self.assertEqual(d.graph(self.f,"operator","pump",1),{})
        with self.assertRaises(ValueError):d.graph(self.f,"operator","pump",4)
    def test_graph_increment_fixture_only(self):
        base=d.retrieval(self.f);g=d.retrieval(self.f,True)
        self.assertEqual(base["cases"][0]["expected_hits"],1)
        self.assertEqual(g["cases"][0]["expected_hits"],2)
        self.assertEqual(g["leakage_count"],0)
        self.assertTrue(g["cases"][1]["abstain"])
    def test_envelope(self):
        x=e.calc(self.a)
        self.assertAlmostEqual(x["average_events_per_second"],100000/60)
        self.assertEqual(x["peak_events_per_second"],5000)
        self.assertEqual(x["daily_events"],144000000)
        self.assertEqual(x["raw_gb_per_day_decimal"],72)
        self.assertAlmostEqual(x["retained_tb_decimal"],2.592)
    def test_envelope_invalid_multiplier(self):
        self.a["compression_ratio"]=1.5
        with self.assertRaises(ValueError):e.calc(self.a)
    def test_envelope_invalid_mode(self):
        self.a["mode"]="ACTUAL"
        with self.assertRaises(ValueError):e.calc(self.a)
    def test_native_guard(self):
        m=module("native_maintenance",LAB/"native/maintenance.py")
        with self.assertRaises(ValueError):m.run(None,"")
    def test_manifest_hashes(self):
        out=self.path/"demo";d.run("all",out);m=d.load(out/"manifest.json")
        self.assertEqual(m["live_calls"],0);self.assertFalse(m["approval"])
        self.assertEqual(len(m["results"]),5)
        for a in m["results"]:
            self.assertEqual(a["sha256"],d.sha(out/a["file"]))
            self.assertEqual(d.load(out/a["file"])["mode"],"SYNTHETIC_OFFLINE")
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):d.run("all",self.path)
    def test_private_output(self):
        with self.assertRaises(ValueError):d.run("all",ROOT/"public-output")
if __name__=="__main__":unittest.main()
