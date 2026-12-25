# Workbench V3.9 — Enterprise Industry Solution Accelerators

Six remaining original fictional industries, alongside [V3.7 energy and utility](../energy-utility-accelerator/README.md). Shared CLI and data contracts; six individual architecture, discovery, RFP, PoV, migration and executive business-case guides. All synthetic. No customer compliance, live results or approvals.

| Sector | Solution |
|---|---|
| [Banking](sectors/banking/README.md) | Risk reporting and fraud analytics |
| [Insurance](sectors/insurance/README.md) | Claims analytics and document retrieval |
| [Manufacturing](sectors/manufacturing/README.md) | Equipment quality and predictive maintenance |
| [Retail](sectors/retail/README.md) | Demand forecasting and BI |
| [Healthcare](sectors/healthcare/README.md) | Operations and document search |
| [Telecommunications](sectors/telecommunications/README.md) | Network telemetry and customer analytics |

```bash
mkdir -p "$HOME/workbench-industry"
python3 industry-accelerators/demo.py check
python3 industry-accelerators/demo.py run all --out "$HOME/workbench-industry/demo-01"
python3 industry-accelerators/demo.py plan BANK
python3 -m unittest discover -s tests -v
```
Python 3.11+ standard library. No model or cloud calls. New private output folder, no overwrite. [Source register](source-register.md), [integration](integration.md), [data contracts](data-contracts.md), [demo runbook](demo-runbook.md), [status](status.md). Native SQL files are read-only inline fixture starters, not executed here. Use V3.4 for approved workspace tests and V3.5 for financial models. All actual evidence remains private.
