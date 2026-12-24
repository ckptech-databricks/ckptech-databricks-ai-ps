"""V3.5 synthetic calculations and XLSX cached formula verification; no vendor or cloud calls."""
import copy, hashlib, importlib.util, math, unittest, zipfile
from pathlib import Path
from decimal import Decimal
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]; MODULE=ROOT/"commercial-intelligence"
spec=importlib.util.spec_from_file_location("finops_calculator",MODULE/"calculator.py")
calc=importlib.util.module_from_spec(spec);spec.loader.exec_module(calc)
NS={"m":"http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
class FinOpsTest(unittest.TestCase):
    def setUp(self):
        self.a=calc.load(MODULE/"examples/illustrative-assumptions.json")
    def test_exact_three_platforms(self):
        self.assertEqual(set(calc.NAMES),{p["name"] for p in self.a["platforms"]})
        self.assertEqual(len(calc.calculate(self.a)["platforms"]),3)
    def test_illustration_always_blocked_for_commitment(self):
        x=calc.calculate(self.a)
        self.assertEqual(x["decision_status"],"BLOCKED_FOR_CUSTOMER_COMMITMENT")
        self.assertTrue(all(p["decision_status"]=="ILLUSTRATIVE_ONLY" for p in x["platforms"]))
    def test_db_metered_quantity(self):
        p=calc.calculate(self.a)["platforms"][0]
        self.assertEqual(p["years"][0]["metered_quantity_month"],20000)
        self.assertEqual(p["years"][0]["meter_cost_year"],132000)
    def test_snowflake_metered_quantity(self):
        p=calc.calculate(self.a)["platforms"][1]
        self.assertEqual(p["years"][0]["metered_quantity_month"],8000)
        self.assertEqual(p["years"][0]["meter_cost_year"],158400)
    def test_fabric_paid_capacity_not_demand(self):
        p=calc.calculate(self.a)["platforms"][2]
        self.assertEqual(p["years"][0]["work_resource_hours_month"],1500)
        self.assertEqual(p["years"][0]["metered_quantity_month"],5840)
        self.assertEqual(p["years"][2]["metered_quantity_month"],5840)
        self.assertEqual(p["years"][0]["meter_cost_year"],Decimal("13315.20"))
    def test_separate_infrastructure(self):
        p=calc.calculate(self.a)["platforms"][0]
        self.assertEqual(p["years"][0]["infra_year"],24000)
    def test_transition_formula(self):
        self.assertEqual(calc.transition(self.a["platforms"][0]),82800)
    def test_base_tco_reference(self):
        x=calc.calculate(self.a)
        self.assertEqual([p["tco_36m"].quantize(Decimal(".01")) for p in x["platforms"]],
                         list(map(Decimal,["822008.86","850850.81","270278.23"])))
    def test_cost_per_success(self):
        x=calc.calculate(self.a)["platforms"][0]["years"][0]
        self.assertEqual(x["cost_per_success"],x["run_cost"]/120000)
    def test_npv_and_roi(self):
        p=calc.calculate(self.a)["platforms"][0]
        self.assertAlmostEqual(float(p["npv"]),320836.9947407963,places=6)
        self.assertAlmostEqual(float(p["transition_roi"]),4.953314492753623,places=8)
        self.assertEqual(p["first_break_even_year"],1)
    def test_zero_transition_undefined_roi(self):
        p=self.a["platforms"][0]
        for k in ("labor_days","tooling","dual_run_months"):p[k]=0
        x=calc.calculate(self.a)["platforms"][0]
        self.assertIsNone(x["transition_roi"]);self.assertEqual(x["first_break_even_year"],0)
    def test_no_break_even(self):
        self.a["baseline_fixed"]=0;self.a["baseline_variable"]=0
        for p in self.a["platforms"]:p["annual_benefit"]=0
        x=calc.calculate(self.a)
        self.assertTrue(all(p["first_break_even_year"] is None for p in x["platforms"]))
    def test_capacity_blocked(self):
        self.a["platforms"][2]["selected_units"]=1
        x=calc.calculate(self.a)["platforms"][2]
        self.assertEqual(x["fit_screen"],"BLOCKED")
        self.assertEqual(x["decision_status"],"ILLUSTRATIVE_ONLY")
    def test_sensitivity_grid(self):
        x=calc.calculate(self.a)
        self.assertEqual(len(x["sensitivity"]),27)
        for p in x["platforms"]:
            s=[q for q in x["sensitivity"] if q["platform"]==p["platform"] and q["demand_multiplier"]==1 and q["meter_rate_multiplier"]==1]
            self.assertEqual(len(s),1);self.assertEqual(s[0]["tco_36m"],p["tco_36m"])
    def test_fabric_fixed_capacity_meter_sensitivity(self):
        x=calc.calculate(self.a)
        s=[q for q in x["sensitivity"] if q["platform"]=="Fabric" and q["meter_rate_multiplier"]==1]
        self.assertEqual(len({q["tco_36m"] for q in s}),1)
    def test_rate_shock_only_meter(self):
        p=self.a["platforms"][0];base=calc.annual(self.a,p,1);high=calc.annual(self.a,p,1,1,1.15)
        self.assertEqual(high["run_cost"]-base["run_cost"],base["meter_cost_year"]*Decimal(".15"))
    def test_reject_wrong_meter(self):
        self.a["platforms"][1]["meter"]="DBU"
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_negative_rate(self):
        self.a["platforms"][0]["meter_rate"]=-1
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_boolean_rate(self):
        self.a["platforms"][0]["meter_rate"]=True
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_nonfinite(self):
        self.a["monthly_bundles"]=float("nan")
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_capacity_fraction(self):
        self.a["platforms"][2]["selected_units"]=1.5
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_zero_utilization(self):
        self.a["platforms"][2]["utilization"]=0
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_quote_mode(self):
        self.a["mode"]="VERIFIED_QUOTE"
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_currency_mix(self):
        self.a["currency"]="INR"
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_reject_bad_sensitivity(self):
        self.a["demand_multipliers"]=[1.2,1,.8]
        with self.assertRaises(ValueError):calc.calculate(self.a)
    def test_workbook_bytes_and_package(self):
        p=MODULE/"models/workbench-v3.5-finops.xlsx"
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),"581dbfb93622e2ccdc507e756e59b1259684dbacede8d163fa7cc8692c77e334")
        with zipfile.ZipFile(p) as z:
            self.assertIsNone(z.testzip())
            w=ET.fromstring(z.read("xl/workbook.xml"))
            self.assertEqual([e.attrib["name"] for e in w.findall("m:sheets/m:sheet",NS)],["Guide","Assumptions","Metering","Migration","Sizing","TCO","Value","Sensitivity","Sources"])
            self.assertGreaterEqual(sum(n.startswith("xl/comments") for n in z.namelist()),3)
            for n in z.namelist():
                if n.startswith("xl/worksheets/sheet") and n.endswith(".xml"):
                    tree=ET.fromstring(z.read(n))
                    self.assertFalse(any(c.attrib.get("t")=="e" for c in tree.findall(".//m:c",NS)),n)
    def test_workbook_cached_formula_parity(self):
        # Read cached values only; this is not native Excel recalculation.
        p=MODULE/"models/workbench-v3.5-finops.xlsx"
        result=calc.calculate(self.a)
        with zipfile.ZipFile(p) as z:
            def cell(num,address,formula=True):
                t=ET.fromstring(z.read(f"xl/worksheets/sheet{num}.xml"))
                c=t.find(f".//m:c[@r='{address}']",NS)
                self.assertIsNotNone(c,address)
                if formula:self.assertIsNotNone(c.find("m:f",NS),address)
                return float(c.findtext("m:v",None,NS))
            for i,model in enumerate(result["platforms"]):
                self.assertAlmostEqual(cell(4,f"I{i+4}"),float(model["transition_cost"]),places=6)
                self.assertAlmostEqual(cell(6,f"E{i+16}"),float(model["tco_36m"]),places=6)
                self.assertAlmostEqual(cell(7,f"I{i+4}"),float(model["npv"]),places=6)
                self.assertAlmostEqual(cell(7,f"J{i+4}"),float(model["transition_roi"]),places=8)
                for y,row in enumerate(model["years"]):
                    n=4+i*3+y
                    self.assertAlmostEqual(cell(5,f"C{n}"),float(row["bundles_month"]),places=6)
                    self.assertAlmostEqual(cell(5,f"D{n}"),float(row["work_resource_hours_month"]),places=6)
                    self.assertEqual(cell(5,f"E{n}"),row["required_units"])
                    self.assertAlmostEqual(cell(5,f"H{n}"),float(row["metered_quantity_month"]),places=6)
                    self.assertAlmostEqual(cell(6,f"H{n}"),float(row["run_cost"]),places=6)
            for n,row in enumerate(result["sensitivity"],4):
                self.assertAlmostEqual(cell(8,f"D{n}"),float(row["tco_36m"]),places=6)
                self.assertEqual(cell(8,f"E{n}"),row["required_units_y3"])
if __name__=="__main__":unittest.main()
