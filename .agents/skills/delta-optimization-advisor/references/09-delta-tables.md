# Context template — delta-tables
Audience: lead SA / approved AI workflow. Purpose: generate layout ADR without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | size; files; protocol; filters; update keys; writers/readers — supply each with evidence ID |
| Optional context | history and maintenance |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | layout ADR; options, unknowns, sources, test and owner |
| Human validation | check compatibility and correctness |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
