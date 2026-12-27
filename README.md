Local LLM Spreadsheet Assistant

A local tool that helps people work with Excel files by asking questions in plain language. The language model runs on the user's own computer through Ollama, so the spreadsheet never goes to a cloud service.

Why we are doing this
Many companies keep important data in Excel, for example salaries, accounting and customer lists. Tools like ChatGPT or Copilot can analyse these files, but only if the file is uploaded to someone else's servers, and many organisations cannot do that. Local chat tools exist, but they usually read the table as plain text, make mistakes with numbers and keep no record of what was asked. We want to build something that works fully offline, shows how it got every number and keeps a log.

Who it is for
Accountants, analysts and office staff in finance or administration who work with confidential Excel files every day.

What we want to get
A working prototype with a web page, a backend and Ollama.
Answers about an Excel file together with the code or Excel formula that produced them.
A check that the numbers were really calculated and not guessed by the model.
Simple login and an activity log.
A test report with accuracy and speed numbers.

Team
Rassul Aidarbek, group SE-2411. Backend, Ollama integration, API and security.
Damir Zarkesh, group SE-2411. Reading and cleaning Excel files, web interface, test files and testing.
Supervisor: Abzal Kyzyrkanov.

Scope and current status
Included: xlsx files with several sheets, formulas, merged cells and messy headers. CSV as a simple import. Questions in natural language. Excel formula generation. Cleaning suggestions. Saving results to a new sheet or a new file. Ollama. Login and activity log.
Not included: training our own models, cloud hosting, macros, old xls files, many users editing at the same time.
Status at PA2 (December 2026): requirements, design and plan are done; a proof of concept of the sandboxed code execution works. API, login, log and interface are not built yet.

Technologies
Python, Ollama, FastAPI, openpyxl, pandas, Streamlit, Docker for running generated code safely, SQLite, pytest and Git. The reasons are in docs/technology_comparison.md.

Links
YouTrack: (https://damirzarkesh.youtrack.cloud/issues)

Documents
Requirements and acceptance tests: docs/requirements.md
Standards check: docs/standards_check.md
Architecture: docs/architecture.md, diagrams/, decisions in docs/adr/
Proof of concept results: docs/poc_results.md
API examples and mock-ups: docs/api_examples.md, prototype/mockups.md
Verification plan: docs/verification_plan.md
Plan, risks, management: docs/project_plan.md, docs/risk_register.md, docs/project_management.md
PA1: docs/proposal.md, docs/evidence_of_relevance.md, docs/literature_review.md, docs/system_comparison.md, docs/technology_comparison.md
Supervisor feedback and AI log: docs/supervisor_feedback.md, docs/ai-log.md

How to run and test (needs Docker and Python 3.10+)
    docker build -f sandbox/Dockerfile -t spreadsheet-sandbox .
    pip install -r requirements.txt
    pytest
Ask one question (needs Ollama with the model in LLM_MODEL):
    python scripts/demo.py examples/sales.csv "Total amount by region?"
Model spike against Baseline 1:
    python scripts/spike.py

## How to run the app (Windows)

Requirements: Python 3.12, Docker Desktop (running), Ollama.

First time:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
docker build -f sandbox/Dockerfile -t spreadsheet-sandbox .
ollama pull gemma4:e4b
```

Every time:

```powershell
.\.venv\Scripts\Activate.ps1
$env:LLM_MODEL = "gemma4:e4b"
streamlit run ui/app.py
```

Open http://localhost:8501, upload `examples/sales.csv` and ask `Total amount by region?`.

Run the tests with `pytest`. Stop the app with Ctrl + C.