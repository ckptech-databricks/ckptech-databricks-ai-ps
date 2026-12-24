# governance security

Reviewed 2026-12-25. Documentation facts are scoped; decisions and tests are architect recommendations, not guarantees.

## C10

**Documented:** Unity Catalog uses catalog/schema/object namespace; managed tables and volumes include storage lifecycle management, unlike external assets. [S05](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)

**Decision:** Choose ownership and storage lifecycle.

**Discovery:** Groups, ownership, locations, retention.

**Evidence required:** Test allow/deny including direct storage paths.

Customer applicability and independent validation: unverified.

## C11

**Documented:** AWS networking distinguishes user ingress, control-to-classic compute and serverless-to-resource paths. [S12](https://docs.databricks.com/aws/en/security/network/)

**Decision:** Secure each path independently.

**Discovery:** DNS, routes, egress, firewall.

**Evidence required:** Test allowed and denied traffic.

Customer applicability and independent validation: unverified.

## C12

**Documented:** Unity Catalog documentation covers access control, lineage and auditing. [S05](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)

**Decision:** Design governance operating model.

**Discovery:** Audit retention, lineage coverage, external access.

**Evidence required:** Verify real audit events and exceptions.

Customer applicability and independent validation: unverified.
