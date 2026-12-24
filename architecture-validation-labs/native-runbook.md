# Authorized workspace starter runbook

The workbench runner never connects to Databricks. Nine SQL starters and one reusable PySpark streaming starter are provided; remaining labs have operator procedures plus executable offline/observation evaluators. These are not deployable production implementations. Native code not executed in this release.

## Preflight (human owners)
Confirm an isolated synthetic sandbox, exact cloud/region/runtime/warehouse, identity, supported features, fixed data and workload, budget ceiling, termination/cleanup owner and approvals. No customer data, OT connection, production endpoints, privileges changes, live serving deployments or unapproved spend. Check source notes and current applicable docs. Never run all SQL files in a production editor. Disable unnecessary caches only if appropriate to the agreed test; record actual warm/cold state.

## SQL
```bash
python3 architecture-validation-labs/runner.py sql L01
python3 architecture-validation-labs/runner.py sql L03 --prefix lab_catalog.lab_schema.v34_run001
```
These commands only render SQL, not run it. The latter creates new tables if executed manually. Use a truly unique prefix in a dedicated approved schema; do not use example names blindly. Review each statement, run in the authorized notebook/query editor and capture results and query/profile IDs privately. L03/L05 write only new synthetic tables and fail if existing. L06/L07 require admin-provisioned synthetic table with known test roles; they do not modify permissions. L11 starts with an intentionally empty billing scope; billing owner must replace sentinel IDs and date range manually. Avoid broad account exports. Run repeated baseline/candidate experiments with equal workload and record all outcomes. Do not substitute query-editor elapsed time for end-to-end cost or latency.

## Streaming / recovery
Import the reviewed native/streaming.py into an approved Databricks notebook, then call run(spark, dbutils, approved_volume_root, approved_new_managed_table, unique_run_id, "APPROVED_SYNTHETIC_SANDBOX") only after owner authorization. The new path is /Volumes/catalog/schema/volume/v34_RUNID; table name catalog.schema.v34_RUNID_stream. No overwrite, no automatic removal. Capture report and streaming progress privately. Test bounded restart; do not induce outage or claim regional RPO/RTO. An operator must conduct separate approved freshness, duplicate/late-event, restore and failover tests.

## Network, AI and other operator tests
L09 use security-approved endpoints only and record each path and permission decision; no scanning or active probe shipped. L13/L14 deploy only a separately authorized synthetic retrieval app/index and run held-out paired queries/denial cases. L15 use approved side-effect-free tools and labeled agent evaluation. Export normalized per-case observations using [case format](case-format.md) and raw traces. These procedures do not bundle workspace provisioning or live endpoint adapters because environment, identity and product versions are unknown.

## Cleanup
Owner reviews exact run-created tables and paths, retains raw evidence and removes only authorized synthetic resources through approved procedure. No DROP/DELETE of pre-existing assets, no recursive delete from runner. Stop streaming queries and terminate approved compute per policy; record actual cleanup and any remaining cost. Never treat a failed or interrupted attempt as success.
