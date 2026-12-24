# Evidence dossier and approval protocol
Each engagement folder contains `engagement.json`, `evidence.json`, `approvals.json`, and local `artifacts/`. Use the synthetic example and blank `init` output as templates. IDs are unique. All seven gates apply at final approval; each requirement must map to at least one gate and all gates must be represented. Each applicable requirement/gate pair needs every evidence kind mandated by policy. No AI-generated text counts as independent evidence.

`engagement.json`: id, title, scope (nonempty environment descriptor), tags, requirements [{id,text,gates}], reviewers [{id,role}], risks [{id,severity,status,owner,description}]. Every open critical/high risk blocks. `scope` must match evidence exactly; a changed environment needs new evidence. Reviewer roster and actual identity must be supplied and verified by authorized human. Gate requirements are a minimum; add customer-specific requirements and real sign-offs.

`evidence.json`: list of {id,requirement_id,gate,kind,scope,artifact,sha256,producer,reviewer,reviewed_on,result,source}. Source object requires:
- official-doc: url (HTTPS), section, checked_on, applicability;
- experiment: run_id, procedure, expected, observed, environment;
- commercial-record: reference, currency, basis;
- human-review: review_reference, summary.
Artifact path is relative to dossier, under artifacts/, with actual bytes and SHA-256. Evidence producer must differ from named human reviewer in roster with policy role. `result` = pass/fail/unknown; any fail/unknown blocks the pair until explicitly dispositioned in an external reviewed revision (retain history in versioned private storage). Dates must not be future. Source URL validation is syntactic only; a human must reopen the authoritative source and assess applicability, authenticity and freshness. An experiment record cannot replace raw test logs. Never self-attest or create fake identities.

`approvals.json`: [{role,reviewer,date,digest,decision,reference}]. After reviewing evidence, authorized principal architect records `approve` against digest printed by CLI. Digest binds engagement/evidence records and policy; artifact hashes are verified during validation. Any record change invalidates approval. This is a manual attestation, not a digital signature, authentication or proof of actual human review. Restrict write access and keep external signed approval references. Commercial owner must separately review commercial evidence. Red-team findings belong in risks and cannot be silently dropped.

The CLI validates presence, types, coverage, allowed evidence, path containment, checksums, reviewers, risks and digest. It cannot verify truth, test adequacy, actual identity, URL authority, or legal/commercial authorization. Use a genuine specialist review and real test environment for those. Never approve solely because this script exits 0.
