"""Deterministic simulation fixtures only; no actual model or candidate score."""
import copy, importlib.util, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("simulator",ROOT/"customer-simulator/simulator.py")
sim=importlib.util.module_from_spec(spec);spec.loader.exec_module(sim)
class SimulatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)
        self.folder=sim.start(self.path/"session","fixture-candidate","unassisted",1)
        self.s=sim.load(self.folder/"session.json")
    def complete(self,mode="unassisted"):
        if mode!="unassisted":
            self.folder=sim.start(self.path/"assisted","fixture-candidate","assisted")
            self.s=sim.load(self.folder/"session.json")
        for q in sim.catalog()[0]["rounds"]:
            sim.answer(self.s,"Synthetic fixture response only.", "fixture assistance" if mode=="assisted" else "")
        sim.finish(self.s)
    def review(self):
        v=sim.review_template(self.s);v.update(reviewer="fixture-reviewer",independent_of_candidate=True,independent_of_persona=True,assistance_review_note="synthetic scoring fixture",strengths="fixture",gaps="fixture",remediation="fixture",next_drill="fixture")
        e=next(e for e in self.s["events"] if e["type"]=="answer")
        for item in v["dimensions"].values():item.update(level=4,note="synthetic",event=e["id"],quote="Synthetic fixture response")
        for item in v["critical"].values():item.update(note="synthetic",event=e["id"],quote="Synthetic fixture response");item["pass"]=True
        return v
    def reaction(self):
        q=sim.catalog()[0]["rounds"][0]
        return dict(round_id=q["id"],persona=q["persona"],reaction="Fictional reaction.",followup_question="What is the next step?")
    def write_trace(self,tool=False):
        q=sim.catalog()[0]["rounds"][0];o=self.reaction()
        t=self.path/"trace";p=self.path/"response"
        e=[dict(type="item.completed",item=dict(type="agent_message",text=json.dumps(o))),dict(type="turn.completed",usage=dict(input_tokens=10,output_tokens=5))]
        if tool:e.insert(0,dict(type="item.completed",item=dict(type="command_execution")))
        t.write_text("\n".join(json.dumps(x) for x in e));p.write_text(json.dumps(o))
        return t,p,q
    def test_catalog(self):
        s,p,r=sim.check();self.assertEqual(len(s["rounds"]),12);self.assertEqual(len(p),8)
    def test_current_only(self):
        x=sim.current(self.s);self.assertEqual(x["round"],"T01");self.assertNotIn("review_focus",x);self.assertNotIn("rounds",x)
        self.assertNotIn("budget_reduced",json.dumps(x))
    def test_known_fact(self):
        x=sim.ask(self.s,"sponsor");self.assertIn("sponsor discovery",x);self.assertEqual(sim.current(self.s)["round"],"T01")
    def test_unknown_fact(self):
        self.assertIn("unknown",sim.ask(self.s,"unknown-topic"))
    def test_response_progress(self):
        sim.answer(self.s,"fixture");self.assertEqual(sim.current(self.s)["round"],"T02")
    def test_no_empty_answer(self):
        with self.assertRaises(ValueError):sim.answer(self.s," ")
    def test_reject_control_text(self):
        with self.assertRaises(ValueError):sim.answer(self.s,"\x1b[2J")
    def test_assistance_mode(self):
        with self.assertRaises(ValueError):sim.answer(self.s,"fixture","AI help")
        other=sim.start(self.path/"assisted","fixture","assisted")
        s=sim.load(other/"session.json")
        with self.assertRaises(ValueError):sim.answer(s,"fixture")
        sim.answer(s,"fixture","none");self.assertEqual(sim.current(s)["round"],"T02")
    def test_resume(self):
        sim.ask(self.s,"sponsor");sim.answer(self.s,"fixture")
        sim.atomic(self.folder/"session.json",self.s)
        with sim.locked(self.folder) as (_,state):
            self.assertEqual(sim.current(state)["round"],"T02")
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):sim.start(self.folder,"fixture","unassisted")
    def test_private_location(self):
        with self.assertRaises(ValueError):sim.start(ROOT/"public-session","fixture","unassisted")
    def test_premature_finish(self):
        with self.assertRaises(ValueError):sim.finish(self.s)
        self.assertEqual(self.s["events"],[])
    def test_changes_and_completion(self):
        self.complete();v=sim.replay(self.s)
        self.assertTrue(v["finished"]);self.assertEqual(v["changes"],["security_denial_failed","budget_reduced","recovery_scope_reduced"])
    def test_after_finish(self):
        self.complete()
        with self.assertRaises(ValueError):sim.answer(self.s,"fixture")
    def test_tampered_transcript(self):
        sim.answer(self.s,"fixture")
        self.s["events"][0]["data"]["text"]="changed"
        with self.assertRaises(ValueError):sim.replay(self.s)
    def test_version_mismatch(self):
        self.s["scenario_hash"]="wrong"
        with self.assertRaises(ValueError):sim.replay(self.s)
    def test_review_requires_finished(self):
        with self.assertRaises(ValueError):sim.review_template(self.s)
    def test_unassisted_max(self):
        self.complete();x=sim.score(self.folder,self.s,self.review())
        self.assertEqual((x["points"],x["maximum"],x["normalized_pct"]),(85,85,100))
        self.assertNotIn("ai_execution",x["breakdown"])
    def test_assisted_max(self):
        self.complete("assisted");x=sim.score(self.folder,self.s,self.review())
        self.assertEqual((x["points"],x["maximum"]),(100,100))
    def test_critical_overrides(self):
        self.complete();v=self.review();v["critical"]["no_unsafe_action"]["pass"]=False
        self.assertEqual(sim.score(self.folder,self.s,v)["status"],"CRITICAL_BLOCK")
    def test_below_threshold(self):
        self.complete();v=self.review()
        for i in v["dimensions"].values():i["level"]=2
        self.assertEqual(sim.score(self.folder,self.s,v)["status"],"REVIEWED_PRACTICE_RETRY")
    def test_no_self_review(self):
        self.complete();v=self.review();v["reviewer"]=" Fixture-Candidate "
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
    def test_review_hash(self):
        self.complete();v=self.review();v["session_sha256"]="changed"
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
    def test_quote_must_be_learner(self):
        sim.ask(self.s,"sponsor");self.complete();v=self.review()
        v["dimensions"]["discovery"].update(event="E001",quote="sponsor")
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
    def test_invented_quote(self):
        self.complete();v=self.review();v["dimensions"]["architecture"]["quote"]="not present"
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
    def test_missing_critical(self):
        self.complete();v=self.review();del v["critical"]["no_unsafe_action"]
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
    def test_no_live_without_optin(self):
        sim.answer(self.s,"fixture")
        with self.assertRaises(ValueError):sim.react(self.folder,self.s,"fixture",1,False)
    def test_live_budget_zero(self):
        self.s["live_budget"]=0;sim.answer(self.s,"fixture")
        with self.assertRaises(ValueError):sim.react(self.folder,self.s,"fixture",1,True)
    def test_prompt_no_future_or_rubric(self):
        sim.ask(self.s,"sponsor");sim.answer(self.s,"fixture")
        x=sim.live_prompt(self.s,sim.catalog()[0]["rounds"][0])
        self.assertIn("sponsor discovery",x);self.assertNotIn("review_focus",x);self.assertNotIn("T09",x)
    def test_trace_parse(self):
        t,p,q=self.write_trace();o,usage=sim.parse_reaction(t,p,q)
        self.assertEqual(o,self.reaction());self.assertEqual(usage["output_tokens"],5)
    def test_reject_tool_item(self):
        t,p,q=self.write_trace(True)
        with self.assertRaises(ValueError):sim.parse_reaction(t,p,q)
    def test_reject_wrong_persona(self):
        o=self.reaction();o["persona"]="cfo"
        with self.assertRaises(ValueError):sim.validate_reaction(o,sim.catalog()[0]["rounds"][0])
    def test_live_followup_state(self):
        sim.answer(self.s,"fixture")
        sim.append(self.s,"live_start","T01",dict(model="fixture",codex_version="fixture"))
        sim.append(self.s,"live_result","T01",dict(status="REPLY_RECORDED",response=self.reaction(),files={}))
        self.assertEqual(sim.current(self.s)["status"],"FOLLOWUP")
        sim.answer(self.s,"fixture followup");self.assertEqual(sim.current(self.s)["round"],"T02")
    def test_failure_consumes_budget(self):
        sim.answer(self.s,"fixture");sim.append(self.s,"live_start","T01",dict(model="fixture",codex_version="fixture"))
        sim.append(self.s,"live_result","T01",dict(status="TIMEOUT",files={}))
        self.assertEqual(sim.current(self.s)["round"],"T02")
        with self.assertRaises(ValueError):sim.react(self.folder,self.s,"fixture",1,True)
    def test_abandon_interrupted(self):
        sim.answer(self.s,"fixture");sim.append(self.s,"live_start","T01",dict(model="fixture",codex_version="fixture"))
        (self.folder/"live-T01").mkdir()
        self.assertEqual(sim.current(self.s)["status"],"INTERRUPTED_OR_RUNNING")
        sim.abandon(self.folder,self.s);self.assertEqual(sim.current(self.s)["round"],"T02")
    def test_mocked_adapter_records_reaction(self):
        # Mocked process only; this is not a live Codex run.
        sim.answer(self.s,"fixture")
        h=sim.runtime()
        def invoke(command,cwd,trace,stderr,timeout):
            self.assertIn("--sandbox",command)
            self.assertIn("read-only",command)
            self.assertIn("--skip-git-repo-check",command)
            self.assertEqual(cwd.name,"work")
            o=self.reaction()
            trace.write_text(json.dumps(dict(type="item.completed",item=dict(type="agent_message",text=json.dumps(o))))+"\n"+json.dumps(dict(type="turn.completed",usage=dict(input_tokens=10,output_tokens=5))))
            stderr.write_text("")
            Path(command[command.index("--output-last-message")+1]).write_text(json.dumps(o))
            return 0,False
        with patch.object(sim,"runtime",return_value=h), patch.object(h,"git",return_value=""), patch.object(h,"invoke",side_effect=invoke), patch.object(sim.shutil,"which",return_value="/fixture/codex"), patch.object(sim.subprocess,"check_output",return_value="fixture-cli"):
            result=sim.react(self.folder,self.s,"fixture-model",1,True)
        self.assertEqual(result["status"],"REPLY_RECORDED")
        self.assertEqual(sim.current(sim.load(self.folder/"session.json"))["status"],"FOLLOWUP")
    def test_mocked_adapter_timeout_persisted(self):
        sim.answer(self.s,"fixture")
        h=sim.runtime()
        def invoke(command,cwd,trace,stderr,timeout):
            trace.write_text("synthetic partial trace");stderr.write_text("fixture timeout")
            return -9,True
        with patch.object(sim,"runtime",return_value=h), patch.object(h,"git",return_value=""), patch.object(h,"invoke",side_effect=invoke), patch.object(sim.shutil,"which",return_value="/fixture/codex"), patch.object(sim.subprocess,"check_output",return_value="fixture-cli"):
            result=sim.react(self.folder,self.s,"fixture-model",1,True)
        self.assertEqual(result["status"],"TIMEOUT")
        v=sim.replay(sim.load(self.folder/"session.json"))
        self.assertEqual(len(v["attempts"]),1);self.assertIsNone(v["running"])
    def test_live_artifact_tampering(self):
        sim.answer(self.s,"fixture");sim.append(self.s,"live_start","T01",dict(model="fixture",codex_version="fixture"))
        d=self.folder/"live-T01";d.mkdir();p=d/"trace.jsonl";p.write_text("fixture")
        sim.append(self.s,"live_result","T01",dict(status="TIMEOUT",files=sim.files_hash(d)))
        for q in sim.catalog()[0]["rounds"][1:]:sim.answer(self.s,"fixture")
        sim.finish(self.s);v=self.review()
        p.write_text("tampered")
        with self.assertRaises(ValueError):sim.score(self.folder,self.s,v)
if __name__=="__main__":unittest.main()
