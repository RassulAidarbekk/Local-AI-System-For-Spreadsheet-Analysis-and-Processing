# 2. Standards check
| Source | How it applies here | Where applied |
|---|---|---|
| ISO/IEC/IEEE 29148:2018, requirements engineering [1] | Used: unique ID, one testable statement, priority, verification method, traceability to tests. Not used: full SyRS/StRS document set and formal reviews, too heavy for a two-person prototype | Section 1; docs/requirements.md |
| ISO/IEC/IEEE 42010:2022, architecture description [2] | Used: stakeholders, concerns, views, decisions with rationale. No conformance claim | Section 3; ADRs |
| Law No. 94-V "On Personal Data and Their Protection", amended 2026 [3] | Spreadsheets such as payroll hold personal data. The deploying organisation is responsible for consent and operator duties. Design support: local processing and storage, access control, deletion, logging. Only synthetic data is used in this project | NFR-01, NFR-07, NFR-11, FR-11, FR-14 |
| Law No. 230-VIII "On Artificial Intelligence", in force 18 January 2026 [4] | Sets transparency and safety duties for AI systems. Our reading is that an analysis aid with a human checking the result is not a high-risk use; we still show the code and mark answers as AI-generated | FR-06, FR-08, NFR-12 |

Stakeholders and concerns (42010): users (correct, checkable answers), administrator (access, log), organisation (data stays inside), team (buildable in the term). The legal reading above is the team's own, not legal advice. **The list of applicable national requirements still has to be agreed with the supervisor.**

# References
[1] ISO/IEC/IEEE 29148:2018, Systems and software engineering, Life cycle processes, Requirements engineering. https://www.iso.org/standard/72089.html

[2] ISO/IEC/IEEE 42010:2022, Software, systems and enterprise, Architecture description. https://www.iso.org/standard/74393.html

[3] Republic of Kazakhstan, Law No. 94-V "On Personal Data and Their Protection," 21 May 2013, as amended. https://adilet.zan.kz/eng/docs/Z1300000094

[4] Republic of Kazakhstan, Law No. 230-VIII "On Artificial Intelligence," 17 Nov. 2025. https://adilet.zan.kz/eng/docs/Z2500000230
