# Synthetic data contracts

Every sector has its own fixture.json and README with entity grain. All values are original fictional examples, no real accounts, policies, plants, patient records, network locations or identities. Financial values are integer minor currency units, not regulatory risk or settlement outputs. Role labels are test inputs, never trusted caller-supplied identity in a real app. Dates are illustrative. Read-only demos do not provision any source.

Banking: ordered revisions plus control totals by entity/currency. Insurance: business-line status dictionary and effective policy versions. Manufacturing: reuses V3.7 telemetry/maintenance reference functions on synthetic quality readings and labels. Retail: time-ordered sales baseline, censored stockout periods flagged, WAPE on observable holdout only. Healthcare: encounter aggregates and authorized document IDs; no PHI or clinical guidance. Telecommunications: counter events, event/arrival timestamps, weighted success ratio and separate service counts; not standardized KPI or actual network traffic. Fixtures are tiny; never infer production accuracy or performance.

Production data contracts require key uniqueness, versioning, timezone and currency rules, lineage, retention, permission mapping, owner, schema drift, data quality, replay and reconciliation. No regulatory/standards compliance inferred.
