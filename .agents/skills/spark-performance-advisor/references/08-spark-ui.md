# Context template — spark-ui
Audience: lead SA / approved AI workflow. Purpose: generate root cause hypotheses without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | sanitized screenshot/EXPLAIN; stage/tasks; shuffle; spill; distribution — supply each with evidence ID |
| Optional context | event log and AQE details |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | root cause hypotheses; options, unknowns, sources, test and owner |
| Human validation | compare task distributions and plan |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
