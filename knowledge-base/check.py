"""Static integrity only; not online verification or customer validation."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "knowledge-base"
def load(name):
    return json.loads((KB / name).read_text(encoding="utf-8"))
def main():
    sources, claims, routes = load("sources.json"), load("claims.json"), load("routing.json")
    ids = {s["id"] for s in sources}
    assert len(ids) == len(sources)
    assert all(s["url"].startswith("https://") and s["section"] and s["checked"] for s in sources)
    assert len({c["id"] for c in claims}) == len(claims)
    domains = {p.stem for p in (KB / "domains").glob("*.md")}
    for c in claims:
        assert c["domain"] in domains and c["sources"] and set(c["sources"]) <= ids
        assert c["customer_applicability"] == "unverified" and c["evidence"]
    for group, pattern in [("skills", ".agents/skills/*/SKILL.md"), ("agents", ".codex/agents/*.toml")]:
        actual = {p.parent.name if group == "skills" else p.stem for p in ROOT.glob(pattern)}
        assert set(routes[group]) == actual
        assert all(v and set(v) <= domains for v in routes[group].values())
    print(f"KB static checks passed: {len(sources)} sources, {len(claims)} claims, {len(domains)} domains; {len(routes['skills'])} skills and {len(routes['agents'])} agents.")
if __name__ == "__main__":
    main()
