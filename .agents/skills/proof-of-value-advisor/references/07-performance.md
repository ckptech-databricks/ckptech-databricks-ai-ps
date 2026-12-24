# Context template — performance
Audience: lead SA / approved AI workflow. Purpose: generate hypotheses and test plan without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | job/query ID; versions; data size; baseline; duration; metric units — supply each with evidence ID |
| Optional context | cost and error logs |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | hypotheses and test plan; options, unknowns, sources, test and owner |
| Human validation | engineer reproduces |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
