"""Static playbook and worked dossier consistency checks; not customer validation."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "presales-execution"
def load(p):
    return json.loads(p.read_text())
def rows(p):
    with p.open(newline="") as f:
        return list(csv.DictReader(f))
def main():
    routing = load(P / "stage-routing.json")
    kb = load(ROOT / "knowledge-base/routing.json")
    assert [s["id"] for s in routing] == [f"S{i}" for i in range(8)]
    for s in routing:
        assert (P / s["artifact"]).is_file()
        assert set(s["skills"]) <= set(kb["skills"])
        assert set(s["agents"]) <= set(kb["agents"])
    assert {v for s in routing for v in s["skills"]} == set(kb["skills"])
    assert {v for s in routing for v in s["agents"]} == set(kb["agents"])
    dossier = load(ROOT / "examples/utility/engagement.json")
    policy = load(ROOT / "orchestration/policy.json")
    claims = {c["id"] for c in load(ROOT / "knowledge-base/claims.json")}
    requirements = rows(P / "worked-utility/requirements.csv")
    assert {x["id"] for x in requirements} == {x["id"] for x in dossier["requirements"]}
    for x in requirements:
        assert set(x["kb_claims"].split()) <= claims
        assert (P / "worked-utility" / x["stage_artifact"]).is_file()
    expected = {(q["id"],g,k) for q in dossier["requirements"] for g in q["gates"] for k in policy["gates"][g]["kinds"]}
    requests = rows(P / "worked-utility/evidence-requests.csv")
    actual = {(x["requirement_id"],x["gate"],x["kind"]) for x in requests}
    assert actual == expected and len(requests) == len(expected)
    assert all(x["status"] == "missing" and x["proposed_owner"] == policy["gates"][x["gate"]]["role"] for x in requests)
    assert load(ROOT / "examples/utility/evidence.json") == []
    assert load(ROOT / "examples/utility/approvals.json") == []
    print(f"Playbook static checks passed: {len(routing)} stages, {len(requirements)} requirements, {len(requests)} missing evidence requests; all skill/agent routes.")
if __name__ == "__main__":
    main()
