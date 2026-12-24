# Workbench V3.5 — Commercial Intelligence and FinOps Toolkit

An integrated architecture economics workbook and matching dependency-free Python calculator. **Illustrative only:** no actual rate, customer measurement, effective contract, quote, forecast or procurement recommendation. Numeric defaults are synthetic training assumptions deliberately chosen to exercise the formulas. They do not describe relative platform performance.

![FinOps decision workflow](../images/commercial-intelligence-workflow.svg)

## Deliverables
- [Editable Excel model (nine worksheets)](models/workbench-v3.5-finops.xlsx): common workload assumptions, metering, migration, sizing, 36-month TCO, incremental value/ROI/NPV/payback, 27 sensitivity scenarios and source register.
- [Python calculator](calculator.py) and [matching JSON inputs](examples/illustrative-assumptions.json).
- [Calculation methodology](methodology.md), [official source register](source-register.md), [commercial evidence ledger](templates/commercial-evidence.csv), [CFO business-case template](templates/cfo-business-case.md), [integration and lab handoff](integration.md), [status](status.md).

## Start locally on Intel Mac
Open the XLSX in Excel or a compatible spreadsheet application; edit yellow input cells. Do not change the illustrative status to make a quote. Confirm input integrity screens, compare workload outcomes and capacity fit. For a private calculation:
```bash
mkdir -p "$HOME/workbench-finops"
python3 commercial-intelligence/calculator.py --out "$HOME/workbench-finops/demo-01.json"
python3 -m unittest discover -s tests -v
```
The calculator requires only Python 3.11+ and does not invoke a model or cloud API. For a new scenario copy the JSON outside the public repo and supply --input PRIVATE.json. Use unique output paths. No credentials or customer contracts in Git.

## Boundaries
No direct DBU-credit-CU conversion. Shared normalized bundle must preserve data, correctness, concurrency, SLA, security and mix. Capacity screening is not SKU selection or measured SLA; if blocked, redesign and reprice before comparison. The Fabric model is provisioned capacity only; on-demand and other charges need separate scoped treatment. Do not infer linear prices across SKU sizes. Quote-based cost, measured workload, actual contract, and human review remain mandatory. All seven existing evidence gates remain intact. V3.4 L11 is the measurement entry point, not replaced by this calculator.
