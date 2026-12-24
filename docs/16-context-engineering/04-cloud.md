# Context template — cloud
Audience: lead SA / approved AI workflow. Purpose: generate deployment options without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | provider; region; network; IAM; residency; allowed services — supply each with evidence ID |
| Optional context | subnets and quotas |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | deployment options; options, unknowns, sources, test and owner |
| Human validation | cloud engineer checks routes |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
