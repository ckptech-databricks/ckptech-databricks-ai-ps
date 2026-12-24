# Cloud and security control matrix
Audience: CISO, cloud architect and SA. Inputs: cloud/region, classified data, threat model, regulatory control IDs. All controls below proposed, not approved.

| Control | Design proposal | Test | Owner |
|---|---|---|---|
| Identity | federated groups, scoped workload identity | revoke group; denied read | IAM |
| Network | approved inbound/outbound paths, DNS and private endpoints where supported | resolve endpoints; reject unapproved destination | cloud |
| Storage | governed credentials; deny direct bypass | attempt unauthorized object read | cloud/data owner |
| Data | classify; least privilege; row/column restrictions as applicable | personas positive/negative | governance |
| Audit | retain access and admin events per policy | correlate request to identity | SOC |
| Keys/secrets | scoped key/secret policies, rotation | rotate and test dependency | security |
| AI | authorized retrieval and tools; redacted logs | injection, forbidden doc, tool denial | model risk |
| Resilience | dependency inventory, recovery test | timed restore | SRE |

Cloud comparison: Azure VNet/Entra/ADLS, AWS VPC/IAM/S3, GCP VPC/IAM/GCS are starting vocabulary, not a parity mapping. Check control and compute planes, identities, route/DNS, region and serverless connectivity separately. AI-04/05 draft; CISO reviews each control and rejects exceptions unless authorized. Completion: control evidence, named owners and all mandatory tests pass. Reuse by regulatory scope.
- [Well-architected framework](https://docs.databricks.com/aws/en/lakehouse-architecture/well-architected) (retrieved 2026-12-24; check scope)
- [NET official navigation](https://docs.databricks.com/aws/en/security/network/) (verify exact page and applicability before use)
- [UC official navigation](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (verify exact page and applicability before use)
- [AZ official navigation](https://learn.microsoft.com/en-us/azure/databricks/) (verify exact page and applicability before use)
- [AWS official navigation](https://aws.amazon.com/architecture/) (verify exact page and applicability before use)
- [GCP official navigation](https://cloud.google.com/architecture) (verify exact page and applicability before use)
