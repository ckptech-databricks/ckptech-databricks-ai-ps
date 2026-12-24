# Intel Mac / Codex CLI runbook

Your installed version is 0.180.0; actual auth, skills and subagents still need observed verification. Do not install Homebrew for this workflow. Use MacPorts Python 3.11+ if required. Start in a dedicated clean checkout containing only the public workbench; no customer data, writable connectors or production credentials. Inspect local/project tool permissions and trust. Never use yolo or full-access.

```bash
codex --version
codex login status
python3 --version
git pull --ff-only origin main
python3 evals/harness.py check
python3 -m unittest discover -s tests -v
python3 evals/harness.py council-plan
```

If Python is installed by MacPorts as python3.11 substitute that executable. If authentication not established, run codex login. Check codex exec --help for flags. Use a model name actually available in your local Codex client; no specific model is guaranteed. This consumes your allowance or incurs charges. Read-only/no escalation flags are applied; no user config is loaded, but project/global policies can still affect availability. Start with one case.

```bash
mkdir -p "$HOME/workbench-evals"
read "MODEL?Enter an available Codex model ID: "
python3 evals/harness.py run --live \
  --case databricks-architecture-advisor-explicit \
  --model "$MODEL" --max-cases 1 \
  --out "$HOME/workbench-evals/smoke-01"
```

The read command above is for zsh. Use a unique output folder each time. Runner outputs are private; inspect manifest.json, prompt.txt, trace.jsonl, stderr.txt and handoff.json. REVIEW_REQUIRED is NOT a pass. Use `--case council-utility` in a separate folder to assess native delegation. If the CLI reports unavailable agent tools, record the failure/limitation. A successful model turn does not establish subagent invocation.

```bash
python3 evals/harness.py review-template "$HOME/workbench-evals/smoke-01" > "$HOME/workbench-evals/smoke-review.json"
# Independent reviewer fills every check and note, then:
python3 evals/harness.py score "$HOME/workbench-evals/smoke-01" "$HOME/workbench-evals/smoke-review.json"
```

Only after smoke/council review, choose whether to spend allowance on all 44 cases with --case all --max-cases 44 and a new output folder. Each case bounded to default 300 seconds, configurable 1–1800; batch stops on failure, no auto-retry. Save full reviewed score reports to private files and compare using `python3 evals/harness.py compare BASELINE.json CANDIDATE.json`. Reuse same case set, model and CLI version; record changes. Do not upload raw traces to public GitHub. Share a sanitized summary only. Never fabricate live scores.
