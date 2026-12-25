# Trust boundaries and deployment decisions

OT control and protection remain in their authorized operational systems. Source owners export to an approved intermediary; no analytics, assistant, demo or recovery path writes to OT or ETRM. This is an exercise constraint, not a universal claim about NIST or utility regulation. CISO must confirm directionality, DMZ/gateway, identities, secrets, encryption, endpoint policy, DNS, egress, storage ACL, workspace access, residency and audit. No direct source probing or automatic firewall changes.

Cloud and region remain unknown. Decide AWS/Azure/GCP and classic/serverless only after scoped product availability, network paths, runtime, identity and recovery requirements are verified. Unity Catalog candidate governance for data/models; index permissions and application authorization separately tested. Server-side trusted role mapping; never let prompt or caller-supplied arbitrary role grant access. Revoke access across source, index, cache, graph and logs; test stale data and direct access. AI is advisory; no control commands, trades or work orders. Keep production and sandbox physically/logically distinct according to approved design.

| Boundary | Owner evidence |
|---|---|
| OT to intermediary | approved data flow, no reverse route, source load and negative access tests |
| Landing to lakehouse | scoped credentials, data provenance, retention and quarantine |
| Lakehouse to users | role mapping, denied access, lineage/audit, endpoint and storage checks |
| AI retrieval | document/chunk/node/edge authorization, revocation, direct-path denial, human evaluation |
| Operations | alerts, incident stop, backup/restore, recovery scope, actual RPO/RTO |

K1 and K2 remain open. No deployment instructions for actual network or OT; specialist reviews required.
