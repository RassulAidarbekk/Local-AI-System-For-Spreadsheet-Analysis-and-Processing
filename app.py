"""Web interface.  Run from the project folder:  streamlit run ui/app.py"""
import hashlib
import sys
from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "ui")]
from assistant import history, pipeline  # noqa: E402
from assistant.tables import load_tables  # noqa: E402
from components import LOGO, header, html, is_number, local_status, model_status, show, table  # noqa: E402
from theme import CSS  # noqa: E402

DATA = ROOT / "data"
(DATA / "uploads").mkdir(parents=True, exist_ok=True)
LOG = DATA / "log.db"
EXAMPLES = ["Which region has the highest sales?", "Calculate the average order value.",
            "Find missing values.", "Summarize the data by category."]
PREVIEW_ROWS = 100

st.set_page_config(page_title="Spreadsheet Studio", page_icon=":material/table:", layout="wide")
html(CSS)
state = st.session_state
state.setdefault("page", "Analyze")
state.setdefault("uploads", 0)  # changing the uploader key clears it


def go(page):
    state.page = page


def forget():
    for key in ("file", "last", "pending", "question", "example"):
        state.pop(key, None)
    state.uploads += 1


def receive(key):
    upload = state.get(key)
    if upload is None:
        return
    content = upload.getvalue()
    path = DATA / "uploads" / (hashlib.sha256(content).hexdigest()[:16] + Path(upload.name).suffix.lower())
    if not path.exists():
        path.write_bytes(content)
        path.chmod(0o644)
    forget()
    state.file = (upload.name, path)


def uploader(label):
    key = f"upload{state.uploads}"
    st.file_uploader(label, type=["xlsx", "csv"], key=key, on_change=receive, args=(key,),
                     label_visibility="collapsed")


@st.cache_data(show_spinner="Reading the file...", max_entries=3)
def read(path):
    return load_tables(path)


tables, problem = None, None
if "file" in state:
    name, path = state.file
    try:
        tables = read(str(path))
    except Exception as error:
        problem = error

with st.sidebar:
    html(f'<div class="brand">{LOGO}Spreadsheet Studio</div><div class="label">Workspace</div>')
    with st.container(key="nav"):
        for page, icon in (("Analyze", ":material/table_chart:"), ("History", ":material/history:")):
            st.button(page, icon=icon, on_click=go, args=(page,), use_container_width=True,
                      type="primary" if state.page == page else "secondary")
    if "file" in state:
        status = "Could not be read" if problem else f"{len(tables)} sheet(s), loaded"
        html(f'<div class="side"><div class="label">Current file</div>{escape(name)}<br>'
             f'<span class="meta">{path.suffix[1:].upper()} · <span class="dot {"err" if problem else "ok"}"></span>{status}</span></div>')
    html('<div class="side">' + "<br>".join(
        f'<span class="dot {dot}"></span>{escape(text)}' for dot, text in (local_status(), model_status())) + "</div>")


def analyze():
    header("Analyze your data", "Explore spreadsheets, calculate results and understand your data.")
    if "file" not in state:
        with st.container(key="empty"):
            html('<h3>Start with your spreadsheet</h3><p class="dim">Upload a workbook or CSV, ask a question in plain '
                 'language, and see the answer with the code that calculated it.</p>')
            uploader("Choose a file")
            html('<p class="meta">XLSX or CSV, up to 20 MB</p><br><div class="label">What you can explore</div>'
                 '<div class="explore"><div><b>Sales performance</b><br><span class="meta">Compare totals by region or product</span></div>'
                 '<div><b>Data summaries</b><br><span class="meta">Averages, counts and groups</span></div>'
                 '<div><b>Missing values</b><br><span class="meta">Find empty cells in columns</span></div></div>')
        return

    info, replace, remove = st.columns([6, 1.4, 1.2], vertical_alignment="center")
    kind = "CSV file" if path.suffix == ".csv" else "Excel workbook"
    facts = "Could not be read" if problem else (
        f"{kind}, {len(tables)} sheet(s), {sum(len(df) for df in tables.values()):,} rows, loaded successfully")
    info.markdown(f'<div class="filebar"><b>{escape(name)}</b><br><span class="meta">{facts}</span></div>',
                  unsafe_allow_html=True)
    with replace.popover("Replace file", use_container_width=True):
        uploader("Replace file")
    remove.button("Remove", on_click=forget, use_container_width=True)
    if problem:
        html('<div class="note">This file could not be read. Check that it is a valid XLSX or CSV file, then replace it.</div>')
        with st.expander("Technical details"):
            st.code(str(problem))
        return

    names = list(tables)
    sheet = names[0]
    if len(names) > 1:
        sheet = st.segmented_control("Sheet", names, default=names[0], key=f"sheet-{path.name}") or names[0]
    df = tables[sheet]
    shown = f", first {PREVIEW_ROWS} shown" if len(df) > PREVIEW_ROWS else ""
    html(f'<p class="meta"><b>{escape(sheet)}</b>: {len(df):,} rows, {len(df.columns)} columns{shown}</p>')
    if len(df.columns):
        table(df.columns, df.head(PREVIEW_ROWS).itertuples(index=False, name=None))
    else:
        html('<p class="dim">This sheet is empty.</p>')

    busy = "pending" in state
    with st.form("ask", border=True):
        html('<div class="label">Ask about your data</div>')
        question = st.text_area("Question", key="question", placeholder="Ask a question about your spreadsheet...",
                                label_visibility="collapsed", disabled=busy)
        hint, button = st.columns([5, 1], vertical_alignment="center")
        hint.markdown('<span class="meta">Ctrl or ⌘ + Enter to analyze</span>', unsafe_allow_html=True)
        sent = button.form_submit_button("Analyzing..." if busy else "Analyze", type="primary",
                                         disabled=busy, use_container_width=True)

    def use_example():
        if state.example:
            state.question, state.example = state.example, None

    st.pills("Examples", EXAMPLES, key="example", on_change=use_example, label_visibility="collapsed", disabled=busy)

    if sent:
        if question.strip():
            state.pending = question.strip()
            state.pop("last", None)
            st.rerun()
        st.warning("Type a question first.")
    if busy:
        asked = state.pending
        with st.spinner("Writing the code and running it in the sandbox..."):
            try:
                answer = pipeline.ask(asked, path)
            except Exception as error:
                answer = pipeline.Answer("unavailable", "", error=str(error))
        history.add(LOG, name, asked, answer.code, answer.status)
        state.last = (path.name, asked, answer)
        del state.pending
        st.rerun()

    if state.get("last", ("",))[0] == path.name:
        result(*state.last[1:])


def result(asked, answer):
    html(f'<br><div class="label">Analysis result</div><div class="question">{escape(asked)}</div>')
    if answer.status == "ok":
        columns, rows = history.as_rows(answer.result)
        if len(rows) == 1 and len(rows[0]) == 1:
            value = rows[0][0]
            if is_number(value):
                text = f"{value:,}" if isinstance(value, int) else (
                    f"{value:,.6f}".rstrip("0").rstrip(".") if abs(value) >= 0.001 or not value else show(value))
            else:
                text = show(value)
            html(f'<div class="big {"" if is_number(value) else "text"}">{escape(text)}</div>')
        elif rows:
            html(f'<p class="dim">{len(rows):,} rows returned.</p>')
            table(columns, rows)
            frame = pd.DataFrame(rows, columns=columns)
            if 1 < len(frame) <= 50 and len(columns) == 2 and columns[0] != columns[1] \
                    and pd.api.types.is_numeric_dtype(frame.iloc[:, 1]):
                st.bar_chart(frame, x=columns[0], y=columns[1], color="#526B57", height=280)
        else:
            html('<p class="dim">The calculation returned no rows.</p>')
        html('<p class="meta">AI-generated answer. Check it before you use it.</p>')
        st.download_button("Export result", history.to_xlsx(asked, answer.code, answer.result), "result.xlsx",
                           icon=":material/download:", type="primary")
        status = "Executed successfully"
    else:
        status, message = {
            "blocked": ("Blocked by the sandbox rules, not run", "The generated code was not allowed to run. Try rephrasing the question."),
            "timeout": ("Stopped: time limit", "The calculation took too long. Try a narrower question."),
            "killed": ("Stopped: memory limit", "The calculation needed too much memory. Try a narrower question."),
            "unavailable": ("Not completed", "The analysis could not run. Check that Ollama and Docker are running, then try again."),
        }.get(answer.status, ("Failed during execution", "The calculation failed. Try rephrasing the question."))
        html(f'<div class="note">{message}</div>')
    with st.expander("Calculation details"):
        html(f'<p class="meta">Status: {status}. Attempts: {answer.attempts if answer.code else "not recorded"}.</p>')
        if answer.error:
            st.code(answer.error, language=None)
        if answer.code:
            st.code(answer.code, language="python")
        else:
            html('<p class="dim">No code was generated.</p>')


def activity():
    header("Activity history", "Review your previous spreadsheet analysis requests.")
    rows = history.entries(LOG)
    if not rows:
        with st.container(key="empty"):
            html('<h3>No activity yet</h3><p class="dim">Questions you ask are listed here.</p>')
            st.button("Go to Analyze", icon=":material/history:", on_click=go, args=("Analyze",), type="primary")
        return
    labels = {"ok": "Completed", "blocked": "Blocked"}
    table(["Date and time", "File", "Question", "Status"],
          [(r["time"].replace("T", " "), r["file"], r["question"], labels.get(r["status"], "Failed")) for r in rows])
    with st.expander("Read a full question"):
        row = st.selectbox("Entry", rows, format_func=lambda r: f'{r["time"].replace("T", " ")}  {r["question"][:60]}')
        st.text(row["question"])


analyze() if state.page == "Analyze" else activity()
