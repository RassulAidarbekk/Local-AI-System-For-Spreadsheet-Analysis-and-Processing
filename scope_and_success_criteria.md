# Scope and Success Criteria

## In scope
- xlsx with several sheets, formulas, merged cells, messy headers; CSV import
- Natural-language questions (totals, filters, grouping, ranking, dates, missing values); combining sheets by key
- Excel formula generation; cleaning of dates, currencies, text in number columns; cleaning suggestions
- Results to a new sheet or file; original never changed
- Ollama; Docker sandbox; token login; activity log; simple web interface

## Out of scope
Training or fine-tuning models; cloud hosting; macros; .xls; charts and pivot tables as output; many users editing at once.

## Agreed MVP (proposed, confirm with supervisor)
Login, upload xlsx/CSV, schema and preview, natural-language question, answer with the code that produced it, executed in a no-network Docker sandbox, query logged, original unchanged. Then, in priority order: verifier, formula generation, merging, cleaning.

## Research question, baseline, metrics
RQ: for a local 7-8B quantised model on messy Excel files, how much more accurate are answers when the model writes code executed in a sandbox and checked by a verifier than when the table is pasted into the prompt?
Baseline 1: same model, table in prompt, no code execution. Baseline 2: manual pandas. Optional: cloud model for reference. Temperature 0, three runs per question, machine documented.

## Measurable objectives
| ID | Objective | Requirements |
|---|---|---|
| O1 | Excel module: on all planned test file types (about 8 files: multi-sheet, merged cells, title above table, formulas, CSV with mixed dates, text in number columns, two sheets with known differences) the detected header row and columns match the expected ones. | FR1, FR2, FR3 |
| O2 | Answers: at least 70% of at least 50 hand-checked questions are answered correctly, and accuracy is clearly higher than Baseline 1 (same model, table pasted in the prompt). | FR-04 to FR-06, NFR-04 |
| O3 | Safety: generated code runs in a Docker sandbox without network; all planted network, infinite-loop and memory tests are stopped; zero successful attacks on at least 10 injection files. | FR5, NFR2, NFR3 |
| O4 | Verifier: at least 80% of planted wrong results (at least 5 files) are flagged; formula correctness at least 70%. | FR7, FR8 |
| O5 | Access and logging: automated tests pass for login and file separation; every query has one complete log entry; the original file hash is unchanged after every run. | FR10–FR12 |
| O6 | Speed and footprint: median 30 s or less and 95th percentile 60 s or less per question for files up to 10,000 rows, on documented hardware. | NFR5, NFR6 |
| O7 | Interface: two people who did not build the system upload a file and get an answer without help; where they got stuck is written down. | NFR10 |

## Success criteria
| ID | Criterion | Target | How checked |
|---|---|---|---|
| SC1 | Answer accuracy | ≥ 70% on ≥ 50 questions; higher than Baseline 1 | Benchmark script, 3 runs per question, temperature 0 |
| SC2 | Formula correctness | ≥ 70% | Generated formula vs expected value |
| SC3 | Verifier detection | ≥ 80% of planted errors flagged | Files with deliberately wrong values |
| SC4 | Speed | Median ≤ 30 s, p95 ≤ 60 s | Timing in benchmark, files up to 10,000 rows |
| SC5 | Network isolation | No external connections during a full run | Packet capture |
| SC6 | Prompt injection | 0 successful attacks on ≥ 10 files | Injection test files |
| SC7 | Original file safety | Hash unchanged before and after | Automated check |
| SC8 | Access control and log | All login/separation tests pass; one complete log entry per query | pytest |
| SC9 | Usability | 2 outside users succeed without help | Small usability check |

The project is successful when NFR1-NFR4 pass and the system is clearly more accurate than Baseline 1. The 70% accuracy target is a starting goal; the final target is set after the baseline is measured.