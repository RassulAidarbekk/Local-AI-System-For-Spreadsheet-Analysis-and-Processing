# AI Use Log

# Part 1: Pre-Defense 1 (PA1)

**Project:** Local AI System for Spreadsheet Analysis and Processing
**Team:** Rassul Aidarbek and Damir Zarkesh, group SE-2411, Astana IT University
**Supervisor:** Abzal Kyzyrkanov
**Log date:** 19 December 2026

## 1. Tool and Scope of Use

| Item | Details |
|---|---|
| Tool | Claude (Anthropic), used through the claude.ai chat interface |
| Model / version | Sonnet 5.5 |
| Purpose | Assistance with PA1 documentation: requirements analysis, literature search, gap analysis of the repository, and drafting of documents |
| Not used for | Source code of the system, experimental results, or any measurement data. No such results exist yet at PA1. |
| Data shared with the tool | Public repository documentation and PA1 task description. No personal data, credentials or confidential files. |

## 2. Usage Record

| # | Date | Task | Prompt (summary) | AI output | Team verification | Outcome |
|---|---|---|---|---|---|---|
| 1 | 19 Dec 2026 | Requirements analysis | Asked for help with the PA1 assignment (task file uploaded) | Summary of PA1 requirements and grading criteria | Used as a checklist for planning |
| 2 | 19 Dec 2026 | Literature search | Requested sources on LLMs for spreadsheets, spreadsheet benchmarks, security of LLM-generated code, and local LLM deployment | List of candidate papers and documentation with identifiers | Confirmed sources kept; unconfirmed sources removed |
| 3 | 19 Dec 2026 | Repository gap analysis | Shared the GitHub repository link and asked for gaps against PA1 requirements | List of missing or weak items in the documentation | Findings converted into the repository to-do list |
| 4 | 19 Dec 2026 | Document drafting | Asked for corrections to the identified gaps | Revised literature review and system comparison with sourced claims; drafts of scope and success criteria and of the AI use statement; a Word report | Revised documents committed to the repository after review |
| 5 | 19 Dec 2026 | Repository update support | Asked how to publish the revised files to GitHub | Git and PowerShell instructions; advice on tag handling | Files added to `docs/`; PA1 tag created after final commit |
| 6 | 19 Dec 2026 | Documentation formatting | Asked for a more professional AI log | This revised log | Replaced the earlier draft |

## 3. Verification Practice

- Every cited source was opened by a team member and compared with the claims made about it in the literature review and system comparison.
- Statements about existing systems (ChatGPT, Copilot in Excel, Gemini in Sheets, PandasAI, Open WebUI) are limited to what the cited vendor documentation says; "not stated" is used where it does not say.
- Numerical targets and objectives in the scope and success criteria document are proposals by the team and are to be confirmed with the supervisor.
- Items that could not be verified were removed or marked as open.

## 4. Known Limitations of the AI-Assisted Work

- The literature search was limited to the team's PA1 searches and is not a systematic review.
- AI-generated text may contain errors or invented references; this is why each reference was checked manually.
- Existing-system features change quickly; the comparison reflects sources accessed on 20 December 2026.

## 5. Responsibility Statement

The team takes full responsibility for the content of all submitted documents. AI output was treated as a draft and was reviewed, corrected and approved by the team members before submission. Design decisions, the research question, objectives and success criteria are the team's own.

Rassul Aidarbek, Damir Zarkesh
Date: 19 December 2026

---

# Part 2: PA2 (Project Plan, Requirements and Design)

**Log date:** 27 December 2026

## 1. Tool and Scope of Use

| Item | Details |
|---|---|
| Tool | Claude (Anthropic), claude.ai chat interface |
| Model / version | Sonnet 5.6 |
| Purpose | PA2 report, proof-of-concept code and tests, design documents, setup help and debugging |
| Used for source code | Yes: the proof of concept, its tests, the spike and demo scripts, and additions to the UI mock-up |
| Data shared with the tool | PA1 report, PA2 task description, public repository, terminal output from a team computer (includes a Windows user name and folder paths). No confidential spreadsheets |

## 2. Usage Record

| # | Date | Task | Prompt (summary) | AI output | Team check | Outcome |
|---|---|---|---|---|---|---|
| 1 | 27 Dec 2026 | PA2 draft | "here is our previous assginment and new one you need to do 2nd one here is github link if you need one" (PA1 report, PA2 task and repository link given) | Report, code, tests, diagrams, ADRs, plan, risk register, repository documents | Files unpacked into the repository | Used as the PA2 draft |
| 2 | 27 Dec 2026 | Setup | How to run it; which local model is installed; Docker options; Python and Docker errors | Commands and explanations | Python 3.12 environment set up, sandbox image built | 27 of 27 tests passed on Windows |
| 3 | 27 Dec 2026 | Model run | Shared a timeout error and `ollama run --verbose` output | Suggested a longer time limit, thinking off, and checking warm-up | Demo run with gemma4:e4b | Demo completed |
| 4 | 27 Dec 2026 | Defect | Shared the demo output | Found that the model had invented data from the sample rows; prompt and policy fix with a new test (28 of 28 passed in the tool's environment) | Demo rerun gave correct totals on a team computer | Fix confirmed |
| 5 | 27 Dec 2026 | Final documents | Asked to update the AI log and report with the work done | This log and the updated report | Not yet recorded | Submission version |
| 6 | 27 Dec 2026 | Spike results | Shared demo and `spike.py` output | Added results to the report and this log | Spike run on a team computer: code execution 10/10, Baseline 1 6/10 | Recorded in docs/spike_results.md |

## 3. Verification Status

- Checked on a team computer (Rassul Aidarbek): installation, sandbox image build, 27 automated tests, demo runs, the invented-data fix, the model spike (10 questions).
- Also checked: the 28-test suite after the fix (all passed). Not yet recorded: review of the code, documents, estimates, risk values and cited standards and laws by both members.

## 4. Known Limitations

- Estimates, probabilities, rates and the schedule are AI proposals.
- The legal reading of Laws 94-V and 230-VIII is not legal advice and is not yet agreed with the supervisor.
- A passing test suite does not show that model answers are correct.


---

# Part 3: MTR (Midterm Review)

Tool: Claude Sonnet 5.6, claude.ai, 27 December 2026. Key prompt: "there is previous assignment 2 report and we need to do midterm report and prototype I want some UI parts that will work".

AI output: ui/app.py, src/assistant/history.py, tests/test_history.py, scripts/progress.py, docs/tasks.csv, risk update, report draft. Checked in the tool's environment: 21 tests passed, 9 Docker tests skipped; browser test of the interface with a stand-in model. Team check: not yet recorded.

Team run, 27 December 2026: the interface was run with gemma4:e4b on a 17-row task file; the answer (17) was correct.
