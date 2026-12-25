# Workbench V3.6 — AI Customer Simulation Environment

A persistent terminal-based role-play for principal architecture and pre-sales leadership. Eight stakeholder roles, 12 challenges, three requirement-change injects, on-demand scripted discovery facts, optional live Codex reactions and separate human review. All fictional. No live model execution or candidate score included.

![Simulation workflow](../images/customer-simulation-workflow.svg)

## Start on your Intel Mac (Python 3.11+, no packages)

```bash
mkdir -p "$HOME/workbench-simulations"
python3 customer-simulator/simulator.py check
python3 customer-simulator/simulator.py start --out "$HOME/workbench-simulations/utility-01" --candidate learner --mode unassisted
python3 customer-simulator/simulator.py play "$HOME/workbench-simulations/utility-01"
```

The scripted mode is deterministic, no Codex required. At each challenge type `?topic` to ask for a listed discovery fact, `?other` for an unknown, or enter your response. Type :quit to suspend; resume with play. In assisted mode record actual assistance in each answer (or "none"); use independent read-only Codex sessions as described in [integration](integration.md). For multiline answers use the answer command with --text or --file. Complete all 12 rounds, then `finish SESSION`. No production or assessment approval.

## Optional live persona reaction

Read [live runbook](live-runbook.md). Start with --live-budget 1 (default 0), answer one challenge, then call react with explicit --live and --model. A fresh Codex turn receives only the current answer and revealed facts, not facilitator scoring notes. It returns one reaction and follow-up, stored with raw trace. Reply to follow-up before continuing; no automatic retry on failure. Live output is fictional, untrusted and not authoritative; it may hallucinate, and the fixed script remains authoritative. No model grades itself.

## Review
```bash
python3 customer-simulator/simulator.py review-template "$HOME/workbench-simulations/utility-01" > "$HOME/workbench-simulations/review-01.json"
# Independent reviewer fills the JSON, then:
python3 customer-simulator/simulator.py score "$HOME/workbench-simulations/utility-01" --review "$HOME/workbench-simulations/review-01.json"
```
See [review guide](review-guide.md), [integration](integration.md), [status](status.md). Keep transcripts, actual assistance traces and reviews outside public Git. Future challenges are visible in source; no secure exam or anti-cheating guarantee. Reviewer-record validation is not identity verification. No real customer facts, quotes, cloud resources or approvals.
