# Opportunity qualification and discovery workshop
Audience: lead SA/account team; inputs: sponsor, current-state evidence and decision deadline. Purpose: qualify business and technical fit before committing to architecture. AI-08 organizes sanitized notes; verify with customer.

## 15-question checklist
1. What business outcome and baseline matter, and who owns it?
2. What is the decision deadline, budget authority and procurement process?
3. Which stakeholders can veto or approve the decision?
4. What workloads, systems of record and dependencies exist?
5. What volumes, growth, peak rates and concurrency are observed?
6. What freshness, latency and correctness SLAs matter per workload?
7. What is the cloud, region, network and identity model?
8. Which data classifications, residency and regulations apply?
9. Who owns data products, access and audit?
10. What current incidents, performance bottlenecks and cost baselines exist?
11. What skills, support and operating model are available?
12. What migration windows, reconciliation and rollback are required?
13. Which alternatives and contracts must be considered?
14. Which representative PoV workloads and measurable gates will decide?
15. What evidence, approval and next action are required to proceed?

Workshop: 10m sponsor outcomes, 20m architecture/data, 20m security/operations, 15m commercial, 15m decisions/risks, 10m recap. Capture verbatim requirement ID, evidence, owner, priority, assumption and due date. Qualification gate: sponsor, measurable problem, plausible platform fit, decision process, scope and constraints; missing evidence -> conditional, material mismatch -> no-go. Example: grid analytics latency desired but no OT write access; confirm measurement point and authority. Reuse: customer alias and worksheet.
