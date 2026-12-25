# Workbench V3.7 — Energy and Utility Solution Accelerator

A reusable, fictional industry-specific offering for Meridian Grid & Energy, extending the original V3.2 engagement without changing its dossier. Five use cases, reference architectures, synthetic data, executable offline demonstrations, read-only/manual native starters, RFP and PoV extensions, migration and commercial decision artifacts. No live customer or Databricks results.

![Reference architecture](../images/utility-accelerator-reference-architecture.svg)

| Use case | Decision |
|---|---|
| [EU01 Grid telemetry](architecture/eu01.md) | Choose approved export cadence and streaming versus batch based on freshness and isolation. |
| [EU02 ETRM analytics](architecture/eu02.md) | Keep transactional ETRM authoritative; choose approved export/CDC only after source load and semantic tests. |
| [EU03 Predictive maintenance](architecture/eu03.md) | Compare a simple condition-monitoring baseline with a trained model before adopting predictive maintenance. |
| [EU04 Enterprise RAG](architecture/eu04.md) | Baseline ACL-aware retrieval before answer generation; validate direct and application paths. |
| [EU05 GraphRAG](architecture/eu05.md) | Adopt optional graph retrieval only if paired evaluation proves incremental value. |

## Start on Intel Mac (Python 3.11+, standard library)
```bash
mkdir -p "$HOME/workbench-utility"
python3 energy-utility-accelerator/demo.py check
python3 energy-utility-accelerator/demo.py run all --out "$HOME/workbench-utility/demo-01"
python3 -m unittest discover -s tests -v
```
Each result is labeled synthetic offline, with manifest hashes. No cloud calls. Use a fresh private output path. See [demo runbook](demo-runbook.md), [data model](data-model.md), [source register](source-register.md), [reference architectures](architecture/README.md), [RFP](presales/rfp-response.md), [PoV](presales/pov.md), [migration](presales/migration.md), [commercial and executive business case](presales/business-case.md), [integration](integration.md), [status](status.md). Real customer inputs stay private and require actual evidence. No OT or ETRM writes, automated operational actions or commercial commitments.
