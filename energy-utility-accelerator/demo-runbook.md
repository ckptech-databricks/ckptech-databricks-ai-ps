# Demo runbook — 20-minute fictional workshop

0–2 min: explain outcomes and safety boundary; 2–6 telemetry and replay; 6–9 ETRM revisions and reconciliation; 9–12 maintenance threshold; 12–16 baseline retrieval and ACL-aware graph; 16–20 decision, gaps and PoV. Use actual local JSON outputs, explicitly labeled synthetic, not screenshots of fabricated Databricks execution.

Run demo.py check then demo.py run all --out NEW_PRIVATE_FOLDER. Show dispositions and separate unit aggregates (not energy), as-of active/cancelled trades and currency totals, trained threshold and held-out confusion counts, then denied identity and graph path IDs. No predictive performance inference from four synthetic test rows. No actual LLM generated answer. If any error stop; retain logs and correct in a fresh folder. Manifest is not signed evidence.

Native starters: [telemetry.sql](native/telemetry.sql) and [etrm.sql](native/etrm.sql) are read-only inline synthetic SQL, not full ingestion; [maintenance.py](native/maintenance.py) is a bounded Spark summary requiring authorization; reuse V3.4 L04 streaming starter, L05 merge, L13–L15 AI observation procedures. Review and execute separately in approved isolated workspace only. No endpoint provisioning, credentials, serving requests, live source connection or model training shipped. AI specialist must implement and test authorized index/app/graph with explicit ACL and human evaluation, not treat lexical fixture as Databricks. Native syntax not workspace-executed here.

The customer demonstration remains conditional; no promise of live capability without scoped evidence. All raw records private.
