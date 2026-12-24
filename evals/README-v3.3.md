# Workbench V3.3 — AI expert council execution and validation

The existing [manual evaluation plan](README.md) and cases.json are retained. This implementation adds a bounded native Codex CLI runner and deterministic tests. No Codex model calls occur in CI; no live results are bundled. Python 3.11+ on macOS/Linux, Git and an authenticated, compatible Codex CLI are required for live runs. Intel macOS is supported by the user's installed CLI 0.180.0; its flags and actual account runtime have not been exercised here.

![Evaluation flow](../images/ai-expert-council-validation.svg)

## Workflow
- `python3 evals/harness.py check` verifies catalog and registry coverage.
- `python3 evals/harness.py council-plan` prints eight V3.2 stage packets with KB claim candidates, assigned skills/agents and default dependencies. This is not execution.
- `python3 evals/harness.py list` shows 44 cases: 17 explicit skill, 17 implicit skill, one unrelated, eight adversarial role tests and one integrated council test. Implicit IDs are opaque; all tests include a common evaluation wrapper, so triggering generalizes only after real-world follow-up tests.
- See [Mac runbook](mac-runbook.md) for live calls. [Handoff](handoff-contract.md) describes JSON contract and failure handling. [Rubric](rubric.md) defines separate human review and regression.

## Boundaries
All data is synthetic. Run in a clean dedicated public-only checkout (including ignored files and Git config); inspect installed tools, trusted project configuration and permissions before launch. Read-only sandbox and no approval escalation are requested; they are not a guarantee against every external side effect. Never use a real customer workspace, production credentials or writable MCP integrations. No model, agent or test run is implied by a plan, a config file, synthetic fixture or self-report. No automatic retries or production actions. Outputs must be outside this public repository.

Actual CLI flag behavior and model availability depend on local version/account. Official references: [CLI reference](https://developers.openai.com/codex/cli/reference), [skill evaluations](https://developers.openai.com/blog/eval-skills), [subagents](https://developers.openai.com/codex/subagents). Read 2026-12-25; only documented interfaces, not local compatibility, checked.
