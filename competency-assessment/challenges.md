# 32 architecture decision challenges

C01–C32 below are **competency IDs**, not V3.1 claim IDs (which use a separate namespace). Preserve original targets and hours. The public prompts are practice, not a secure exam. Start with existing week-one baseline (30 min unassisted, 45 min assisted), then gather evidence over the original 12 weeks. No additional 180h. No actual learner assessment supplied.

## C01 — Enterprise architecture

Week 1 · A · target L4 · 5h original allocation · critical

Compare a governed lakehouse with incumbent improvement; defend boundaries and ownership for telemetry and ETRM.

Deliver: architecture option memo with explicit no-go criteria. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: platform engineer verifies region/compute policy. V3.1 claim candidates C02, C03; V3.4 labs L01, L05; V3.7 use cases EU01, EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-01.md).

## C02 — Databricks platform architecture

Week 1 · A · target L4 · 6h original allocation · critical

Choose candidate Databricks compute/data plane and storage options for a constrained cloud; state unsupported features as unknown.

Deliver: scoped component and compute decision. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: platform engineer verifies region/compute policy. V3.1 claim candidates C04, C07, C08; V3.4 labs L01, L09; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-01.md).

## C03 — AI context engineering

Week 1 · A · target L4 · 4h original allocation · critical

Prepare sanitized context, precise deliverable, sources and acceptance checks for two architecture alternatives; identify injection risk.

Deliver: context packet and verification log. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: platform engineer verifies region/compute policy. V3.1 claim candidates C02; V3.4 labs L15; V3.7 use cases EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-01.md).

## C04 — Cloud deployment architecture

Week 2 · B · target L2 · 7h original allocation · high

Trace user, ingestion, storage and compute paths across a proposed cloud boundary; differentiate private endpoints and egress.

Deliver: trust-boundary diagram and path tests. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: cloud/security engineer validates routes and controls. V3.1 claim candidates C04, C05, C11; V3.4 labs L09; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-02.md).

## C05 — Enterprise security

Week 2 · A · target L4 · 8h original allocation · critical

Respond to a request to bypass access controls to speed the demo; distinguish identity, isolation and authorization.

Deliver: threat/control matrix with blocking decision. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: cloud/security engineer validates routes and controls. V3.1 claim candidates C10, C11, C12; V3.4 labs L06, L07, L09; V3.7 use cases EU01, EU04. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-02.md).

## C06 — Enterprise lakehouse architecture

Week 3 · A · target L4 · 5h original allocation · critical

Design raw, validated and curated data products with ownership, quarantine and retention for utility telemetry.

Deliver: layered data product contract. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: data engineer implements production connectors. V3.1 claim candidates C03, C16; V3.4 labs L04, L08; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-03.md).

## C07 — Data engineering architecture

Week 3 · B · target L2 · 5h original allocation · high

Define event keys, schema changes, lineage, idempotency and quality ownership; delegate implementation.

Deliver: pipeline contract and reconciliation plan. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: data engineer implements production connectors. V3.1 claim candidates C03, C14, C16; V3.4 labs L05, L08; V3.7 use cases EU01, EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-03.md).

## C08 — Batch streaming CDC

Week 3 · B · target L3 · 5h original allocation · high

Compare batch, streaming and CDC for late telemetry and ETRM revisions; choose after source-load and freshness tests.

Deliver: ingestion ADR and replay tests. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: data engineer implements production connectors. V3.1 claim candidates C14, C16, C17; V3.4 labs L04, L05; V3.7 use cases EU01, EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-03.md).

## C09 — Spark execution fundamentals

Week 4 · B · target L2 · 5h original allocation · high

Given a long-tail task and shuffle-heavy join, explain execution stages, partitions, skew and spill without assuming the cause.

Deliver: causal diagnosis and requested Spark UI evidence. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: performance engineer reproduces and tunes production. V3.1 claim candidates C15; V3.4 labs L02; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-04.md).

## C10 — Spark performance engineering

Week 4 · B · target L3 · 4h original allocation · high

Plan an equal-output skew/tuning experiment; interpret synthetic imbalance and explain why EXPLAIN alone is insufficient.

Deliver: performance test and diagnosis ADR. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: performance engineer reproduces and tunes production. V3.1 claim candidates C15, C07; V3.4 labs L02; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-04.md).

## C11 — Delta Lake architecture

Week 4 · B · target L3 · 6h original allocation · high

Compare table layout, MERGE replay and clustering alternatives; identify maintenance cost and runtime limitations.

Deliver: layout and update decision memo. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: performance engineer reproduces and tunes production. V3.1 claim candidates C13, C14; V3.4 labs L03, L05; V3.7 use cases EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-04.md).

## C12 — Unity Catalog governance

Week 5 · A · target L4 · 10h original allocation · critical

Design managed/external table ownership and test actual identities, direct path, lineage and audit.

Deliver: UC ownership and access matrix. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: CISO and IAM specialist approve policies. V3.1 claim candidates C10, C12; V3.4 labs L06, L07; V3.7 use cases EU04. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-05.md).

## C13 — AI output validation

Week 5 · A · target L4 · 5h original allocation · critical

Audit an AI answer with unsupported cloud parity, invented citation and savings claim; distinguish trace from truth.

Deliver: red-team correction and evidence ledger. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: CISO and IAM specialist approve policies. V3.1 claim candidates C05, C24, C25; V3.4 labs L15; V3.7 use cases EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-05.md).

## C14 — Compute architecture

Week 6 · B · target L3 · 5h original allocation · high

Compare classic/serverless/SQL compute based on workload constraints and observed usage, not a guessed SKU.

Deliver: compute feasibility and cost decision. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: FinOps verifies invoices and contract rates. V3.1 claim candidates C07, C08, C09, C25; V3.4 labs L01, L12; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-06.md).

## C15 — FinOps and TCO

Week 6 · A · target L4 · 7h original allocation · critical

Reconcile hypothetical units and rates, compare 36-month TCO and sensitivity; distinguish DBUs, credits and CU-hours.

Deliver: FinOps scenario and exclusions. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: FinOps verifies invoices and contract rates. V3.1 claim candidates C22, C23; V3.4 labs L11; V3.7 use cases EU01, EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-06.md).

## C16 — Commercial strategy

Week 6 · A · target L4 · 3h original allocation · critical

A sponsor demands guaranteed savings; propose conditional value case, procurement exceptions and downside.

Deliver: CFO value memo with no binding quote. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: FinOps verifies invoices and contract rates. V3.1 claim candidates C22, C23; V3.4 labs L11; V3.7 use cases EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-06.md).

## C17 — Data modernization

Week 7 · A · target L4 · 4h original allocation · critical

Map incumbent, sources, BI and target data products; choose coexistence and measurable retirement criteria.

Deliver: modernization options and dependency map. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: migration and SRE own runbooks. V3.1 claim candidates C17, C18; V3.4 labs L05, L12; V3.7 use cases EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-07.md).

## C18 — Migration strategy

Week 7 · A · target L4 · 5h original allocation · critical

Design phased migration with read-only ETRM, dual run, reconciliation failure and rollback.

Deliver: wave plan and exit gates. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: migration and SRE own runbooks. V3.1 claim candidates C14, C18; V3.4 labs L05, L10; V3.7 use cases EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-07.md).

## C19 — Production reliability

Week 7 · B · target L2 · 3h original allocation · high

Distinguish checkpoint restart from restore and regional failover; define owner-approved RPO/RTO and drill.

Deliver: recovery scope and evidence request. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: migration and SRE own runbooks. V3.1 claim candidates C16, C18; V3.4 labs L04, L10; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-07.md).

## C20 — DataOps and DevOps

Week 7 · B · target L2 · 3h original allocation · high

Design CI, versioned data contracts, observability, release approval and rollback; distinguish tests from deployment.

Deliver: release and operations handoff. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: migration and SRE own runbooks. V3.1 claim candidates C03, C16; V3.4 labs L08, L10; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-07.md).

## C21 — Enterprise AI and GenAI

Week 8 · B · target L2 · 5h original allocation · high

Compare no-AI, baseline search, advisory ML and GenAI using business value, privacy and evaluation.

Deliver: AI use case and baseline alternatives. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: AI engineer implements and evaluates; CISO signs. V3.1 claim candidates C19, C20, C21; V3.4 labs L13, L15; V3.7 use cases EU03, EU04. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-08.md).

## C22 — RAG and agentic architectures

Week 8 · B · target L3 · 6h original allocation · high

Design ACL-aware baseline retrieval versus optional graph and agent; compare paired questions and trace tool permissions.

Deliver: AI architecture and evaluation plan. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: AI engineer implements and evaluates; CISO signs. V3.1 claim candidates C19, C20, C21; V3.4 labs L13, L14, L15; V3.7 use cases EU04, EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-08.md).

## C23 — AI governance

Week 8 · A · target L4 · 4h original allocation · critical

Handle a simulated denied query returning restricted material; block release and specify revocation, review and retest.

Deliver: AI threat model and corrective plan. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: AI engineer implements and evaluates; CISO signs. V3.1 claim candidates C10, C20, C21; V3.4 labs L07, L13, L14; V3.7 use cases EU04, EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-08.md).

## C24 — Technical customer discovery

Week 9 · A · target L4 · 8h original allocation · critical

Conduct CIO/CISO/operations discovery: clarify outcome, baseline, authority, data access and decision deadline.

Deliver: discovery record and unknowns. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: industry SME verifies domain semantics. V3.1 claim candidates C02, C11; V3.4 labs L09, L11; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-09.md).

## C25 — Solution qualification

Week 9 · A · target L4 · 7h original allocation · critical

Qualify or disqualify a fictional opportunity with ambiguous mandatory hosting and missing budget.

Deliver: qualification and conditional decision. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: industry SME verifies domain semantics. V3.1 claim candidates C05, C25; V3.4 labs L09, L11; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-09.md).

## C26 — RFP RFI RFQ management

Week 10 · A · target L4 · 5h original allocation · critical

Respond to ambiguous mandatory RFP hosting clause; preserve exceptions, proof and reviewer roles.

Deliver: draft compliance matrix. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: engineers execute controlled tests. V3.1 claim candidates C24, C25; V3.4 labs L09; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-10.md).

## C27 — Technical demonstrations

Week 10 · A · target L4 · 3h original allocation · critical

Build a 20-minute synthetic utility demo with audience, expected results, fallback and measured versus illustrative labels.

Deliver: demo script and failure fallback. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: engineers execute controlled tests. V3.1 claim candidates C03, C20; V3.4 labs L08, L13; V3.7 use cases EU01, EU04. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-10.md).

## C28 — Proof-of-concept leadership

Week 10 · A · target L4 · 3h original allocation · critical

Design a narrow technical proof of concept with hypothesis, alternatives, controls, stop rules and raw evidence.

Deliver: technical experiment charter. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: engineers execute controlled tests. V3.1 claim candidates C14, C16; V3.4 labs L04, L05; V3.7 use cases EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-10.md).

## C29 — Proof-of-value leadership

Week 10 · A · target L4 · 4h original allocation · critical

Design outcome-focused PoV with agreed business baseline, thresholds, cost, negative tests and owner review.

Deliver: PoV charter and evidence matrix. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: engineers execute controlled tests. V3.1 claim candidates C21, C22; V3.4 labs L11, L14; V3.7 use cases EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-10.md).

## C30 — Competitive positioning

Week 11 · A · target L4 · 15h original allocation · critical

Compare incumbent, Databricks, Snowflake and Fabric at equal outcomes and scope; explicitly leave unverified parity unknown.

Deliver: competitive scorecard with reversals. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: platform specialists validate each proposal. V3.1 claim candidates C07, C09, C23, C25; V3.4 labs L01, L11, L12; V3.7 use cases EU01. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-11.md).

## C31 — Executive communication

Week 12 · A · target L4 · 8h original allocation · critical

Present a two-minute board recommendation reconciling security, budget and reliability objections with next actions.

Deliver: executive decision and owner handoff. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: review board and customer owners approve. V3.1 claim candidates C02, C23, C25; V3.4 labs L07, L10, L11; V3.7 use cases EU01, EU02. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-12.md).

## C32 — AI-assisted technical reasoning

Week 12 · A · target L4 · 7h original allocation · critical

Use AI council where authorized to analyze conflicting claims, verify scoped sources, reject unsupported output and defend your own decision.

Deliver: observed AI trace, critique and independent defense. Cite actual alternatives, decision, evidence gaps, risk, owner and stop criteria. Unassisted: no AI/notes/search during challenge; document conditions. Assisted: use authorized existing tools, record actual assistance and limitations; independent defense still required for L4. Specialist: review board and customer owners approve. V3.1 claim candidates C21, C24, C25; V3.4 labs L14, L15; V3.7 use cases EU05. These are learning resources, not observed execution. [Roadmap](../docs/01-learning-roadmap/week-12.md).
