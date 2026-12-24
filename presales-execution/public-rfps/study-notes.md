# Public procurement study notes

## P01 — Central Bank of India
[Issuer listing](https://centralbank.bank.in/en/node/225068); [original RFP](https://centralbank.bank.in/sites/default/files/2026-02/rfp%20for%20data%20transformation%20and%20ai%20banking%20gem_2026_b_7203650_06022026.pdf), dated 6 February 2026. Listing shows later submission date 23 June 2026 and corrigenda. Selected pp. 23–28 and 376 reviewed; p.26 screenshot inspected. Scope includes implementation through operations, migration, knowledge transfer, lakehouse and AI. Section 6.3.1 includes reliability, schema evolution, recovery, ingestion and interoperability. Section 6.3.1 also refers to on-premises infrastructure (p.27); do not assume managed-cloud fit. Section 6.2 calls for OEM involvement and sign-off. Annexure 36 covers security undertakings. Exercise: classify deployment constraint as BLOCKED until clarified; draft data consistency test, HLD/LLD and OEM review request. No assertion of Databricks eligibility. Addenda not reviewed.

## P02 — Office for Students
[Official notice PDF](https://www.find-tender.service.gov.uk/Notice/000055-2026/PDF), notice 2026/S 000-000055, published 2 January 2026, PRN2477. Scope p.1 references existing Azure Databricks and AI/automation development and staff upskilling. Page 4 evaluation weights quality 70%, price 20%, social value 10%. Submission deadline listed 28 January 2026. Exercise: plan technical delivery and skills transfer, then score mock proposal against weights; no invented detailed requirement or contract outcome. Text retrieved; screenshot and full pack unavailable.

## P03 — Maryland Health Benefit Exchange
[Original IFB](https://www.marylandhbe.com/wp-content/uploads/2023/12/Databricks-Subscription-IFB-BPM041185.pdf), issue 21 December 2023; [revised IFB](https://www.marylandhbe.com/wp-content/uploads/2024/01/Databricks-Subscription-IFB-BPM041185-Revised.pdf), section 2 p.6 describes 12-month Databricks AWS subscription and support requirements. Exercise: identify entitlement, support, eligibility and rate evidence; verify current SKU/terms directly. It is an IFB, not an architecture RFP. Selected text only; check latest addenda.

## P04 — Princeton School of Public and International Affairs
[Issuer RFP PDF](https://accelerator.spia.princeton.edu/sites/g/files/toruqf7756/files/documents/Support%20Data%20Engineer.pdf), sections 1–8. Planned Q1 2026 engagement, approximately half-time engineering support for ~25 TB of existing Delta tables. Focus is steady-state maintenance, quality, performance, cost visibility and documentation, not major redesign. Deliverables and personnel qualifications are described; the deadline is December 12 without explicit year in the text. Exercise: qualify staffing fit, propose measurable baseline and operational deliverables, exclude unrequested migration. Technical lead should delegate implementation to qualified engineers. Source text read; screenshot unavailable. No award or live status asserted.

## Leads not promoted to verified originals
- CDIC: [CanadaBuys notice](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-355-38336458) inaccessible; [third-party lead](https://borealinsight.ca/tenders/cb-355-38336458). Do not quote clauses or treat eligibility as confirmed.
- PPAC: [official portal](https://eprocure.gov.in/eprocure/app?component=%24DirectLink&page=FrontEndTenderDetails&service=direct&session=T&sp=SB%2BHqIWCAxE%2FDdoRa1aWFQOSJge%2FMOuBR%2BaAsI38I%2Bs4%3D) session expired; retrieve tender through issuer before use.

## Practice
Use the matrix template to paraphrase one clause at a time with page and revision. Separate source fact from proposed response. Ask for proof, reviewer and missing constraints. No actual bid submission.
