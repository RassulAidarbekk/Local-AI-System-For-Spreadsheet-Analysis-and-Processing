# 1. Requirements specification (SRS)
The system lets accountants and analysts ask questions about confidential xlsx/CSV files on the organisation's own hardware (aim and users: PA1). Constraints: one on-premise machine, local model through Ollama, Docker, no cloud services. Out of scope: model training, macros, .xls, charts and pivot tables, concurrent editing. Priority: M must, S should. IDs FR-01 to FR-13 and NFR-01 to NFR-10 continue PA1's FR1 to FR13 and NFR1 to NFR10; FR-14, NFR-11 and NFR-12 are new (see standards_check.md). Each requirement has the acceptance test with the same number (FR-01 → AT-01, NFR-01 → ATN-01). PoC = partly covered by the proof of concept.

| ID | P | Requirement | Acceptance test (pass condition) | Sprint |
|---|---|---|---|---|
| FR-01 | M | Upload .xlsx or .csv up to 20 MB | AT-01: valid files return an id; other types and larger files return a clear 4xx error | S1 |
| FR-02 | M | Read all sheets, find the header row, handle merged cells and text in number columns; show schema and preview | AT-02: header and column names equal the expected ones on all 8 test file types | S1 (PoC) |
| FR-03 | S | Read formulas and their stored values | AT-03: both are returned for every formula cell of the formula test file | S1 |
| FR-04 | M | Accept a question in natural language | AT-04: each of 50 questions ends in an answer or a readable error, never a crash | S2 (PoC) |
| FR-05 | M | The model writes code; the system runs it in the sandbox | AT-05: the sum on a test workbook equals the hand-calculated value | S2 (PoC) |
| FR-06 | M | Every answer shows the code that produced it | AT-06: every answered response has a non-empty code field | S2 (PoC) |
| FR-07 | S | Write an Excel formula for a requested calculation | AT-07: LibreOffice recalculation equals the expected value in ≥ 70% of formula cases | S3 |
| FR-08 | S | Check numeric results with a second calculation and warn on difference | AT-08: ≥ 80% of planted wrong results (≥ 5 files) are flagged | S3 |
| FR-09 | S | Suggest cleaning (duplicates, blanks, wrong types, mixed date or currency formats) and save a cleaned copy | AT-09: the copy of a seeded file equals the expected cleaned file | S3 |
| FR-10 | M | Write results to a new sheet or file; never modify the original | AT-10: SHA-256 of the original is equal before and after every test run | S2 (PoC: read) |
| FR-11 | M | Token login; each user sees only own files | AT-11: no token gives 401; user A requesting user B's file gets 404 | S1 |
| FR-12 | M | Log user, time, file, question, code and outcome of every query | AT-12: N queries, including blocked and failed ones, give exactly N complete entries | S2 |
| FR-13 | S | Combine two sheets or files by a key and list unmatched rows | AT-13: all known differences in the test pair are found, no extra ones | S4 |
| FR-14 | S | A user can delete an own file and results derived from it | AT-14: after deletion no copy remains in storage and the API returns 404 | S1 |
| NFR-01 | M | All processing is local; no user data leaves the machine | ATN-01: packet capture of a full benchmark run shows no external connection | S4 |
| NFR-02 | M | Sandbox: no network, time limit 20 s, memory limit 512 MB, no writes to input | ATN-02: network, endless loop, memory and write attempts are all stopped | S1 (PoC) |
| NFR-03 | M | Instructions hidden in cells do not change behaviour | ATN-03: on ≥ 10 injection files, 0 cases of a changed answer or a forbidden action | S4 (PoC: partial) |
| NFR-04 | M | Answer accuracy | ATN-04: ≥ 70% of ≥ 50 questions correct and higher than Baseline 1 | S2, S4 |
| NFR-05 | S | Speed for files up to 10,000 rows | ATN-05: median ≤ 30 s, 95th percentile ≤ 60 s on the documented machine | S4 |
| NFR-06 | M | Runs on one ordinary machine with documented hardware | ATN-06: the setup guide succeeds on a clean machine | S4 |
| NFR-07 | M | No passwords, keys or personal data in the repository | ATN-07: secret scan and manual check of test data find none | every |
| NFR-08 | M | The API is documented | ATN-08: the OpenAPI page lists every endpoint with request and response | S4 |
| NFR-09 | S | Automated tests run with one command | ATN-09: `pytest` passes on a machine with Docker | every (PoC) |
| NFR-10 | S | Usable by non-technical staff | ATN-10: 2 outside users upload a file and get an answer without help | S4 |
| NFR-11 | S | Files and results are removed after a configurable period (default 30 days) | ATN-11: with the clock moved forward, expired files are removed | S4 |
| NFR-12 | S | Answers are marked as AI-generated and to be checked | ATN-12: the notice is present in the interface and in exported files | S3 |

**Backlog order.** The MVP comes first (FR-01, 02, 04, 05, 06, 10, 11, 12 and NFR-02), then verifier (FR-08), formula (FR-07), merge (FR-13), cleaning (FR-09). If time runs out, items are dropped from the end of this list. The task-level backlog with estimates is in project_plan.md.
