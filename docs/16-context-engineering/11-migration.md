# Context template — migration
Audience: lead SA / approved AI workflow. Purpose: generate wave plan without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | workload ID; owner; dependencies; SLA; source/target; rollback — supply each with evidence ID |
| Optional context | code inventory and outage windows |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | wave plan; options, unknowns, sources, test and owner |
| Human validation | migration owner verifies inventory |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
