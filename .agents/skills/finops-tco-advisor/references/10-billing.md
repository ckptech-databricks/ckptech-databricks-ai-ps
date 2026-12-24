# Context template — billing
Audience: lead SA / approved AI workflow. Purpose: generate unit cost and reconciliation without invented context.

| Field | Entry |
|---|---|
| Customer alias, owner, date, scope | [ ] |
| Mandatory context | SKU; usage unit; date; effective rates; included infra; invoice — supply each with evidence ID |
| Optional context | tags and credits |
| Missing evidence / blocking? | [field, impact, owner, due date] |
| Assumptions | [assumption, confidence, falsifier] |
| Sensitive information | [classification, redact/tokenize, approved environment] |
| Expected output | unit cost and reconciliation; options, unknowns, sources, test and owner |
| Human validation | FinOps verifies rates |

Do not upload credentials, raw customer data, restricted diagrams, contract rates or identifying records to unapproved AI. Use synthetic/aggregated substitutes, remove secret URLs/IDs from logs, and record redaction. If a mandatory field is unknown, request it or make a clearly conditional recommendation. Completion: owner-approved context and traceable output; reusable by customer alias.
