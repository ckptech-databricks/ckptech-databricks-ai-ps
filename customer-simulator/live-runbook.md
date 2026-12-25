# Live Codex persona runbook

Target: your Intel Mac with Codex CLI 0.180.0 and Python 3.11+. Actual local auth and CLI behavior not tested here. Use dedicated synthetic-only checkout, no production credentials or writable connectors, inspect trust/configuration and tool permissions. The role-player must not call tools; read-only sandbox and approval never are requested, not a complete external isolation guarantee. Reuse V3.3 invoke and trace parsing; one fresh turn per request, private empty working folder, no shell interpolation. No automatic retry, max 12 attempts/session, timeout 1–300 sec. Failed attempts consume budget. Reject unexpected tool-item types in observed JSONL; trace cannot prove absence of every side effect. Review failures privately.

```bash
codex --version
codex login status
codex exec --help
mkdir -p "$HOME/workbench-simulations"
python3 customer-simulator/simulator.py start --out "$HOME/workbench-simulations/utility-live-01" --candidate learner --mode assisted --live-budget 1
python3 customer-simulator/simulator.py show "$HOME/workbench-simulations/utility-live-01"
python3 customer-simulator/simulator.py answer "$HOME/workbench-simulations/utility-live-01" --text "Your actual response" --assistance "none"
read "MODEL?Enter an available Codex model ID: "
python3 customer-simulator/simulator.py react "$HOME/workbench-simulations/utility-live-01" --live --model "$MODEL"
python3 customer-simulator/simulator.py play "$HOME/workbench-simulations/utility-live-01"
```

The answer text above is a placeholder, not a sample scored answer. Use unique directories. zsh read syntax shown. Each live call consumes allowance or charges; budget is call count not a dollar cap. If a response is accepted, play asks for the follow-up; if failed, review trace and continue scripted. If interrupted while running, record failure with `abandon SESSION` after confirming local process stopped; no proof of remote cancellation. Never publish raw prompts/traces. Use V3.3 to verify actual skill/agent delegation separately. Live persona is not an independent reviewer. Official interfaces: [Codex noninteractive execution](https://developers.openai.com/codex/cli/reference), [structured JSONL evals](https://developers.openai.com/blog/eval-skills), [isolated read-only example](https://developers.openai.com/cookbook/examples/codex/code_modernization), reviewed 2026-12-25. No guarantee of local version compatibility.
