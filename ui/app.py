"""Web interface.  Run from the project folder:  streamlit run ui/app.py"""
import hashlib
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from assistant import history, pipeline  # noqa: E402
from assistant.tables import load_tables  # noqa: E402

DATA = ROOT / "data"
(DATA / "uploads").mkdir(parents=True, exist_ok=True)
LOG = DATA / "log.db"

st.set_page_config(page_title="Local Spreadsheet Assistant", layout="wide")
st.title("Local LLM Spreadsheet Assistant")
st.caption("Files stay on this computer. Answers are AI-generated: check them.")
ask_tab, log_tab = st.tabs(["Ask", "History"])

with ask_tab:
    upload = st.file_uploader("Spreadsheet (.xlsx or .csv, up to 20 MB)", type=["xlsx", "csv"])
    if upload:
        content = upload.getvalue()
        path = DATA / "uploads" / (hashlib.sha256(content).hexdigest()[:16] + Path(upload.name).suffix.lower())
        if not path.exists():
            path.write_bytes(content)
            path.chmod(0o644)
        try:
            tables = load_tables(path)
        except Exception as error:
            st.error(f"Could not read this file: {error}")
            st.stop()

        for name, df in tables.items():
            with st.expander(f"{name}: {len(df)} rows, {len(df.columns)} columns", expanded=len(tables) == 1):
                st.dataframe(df.head(20).astype(str), hide_index=True)

        question = st.text_input("Question", placeholder="Total amount by region?")
        if st.button("Ask", type="primary") and question.strip():
            st.session_state.pop("last", None)
            with st.spinner("The model is writing and running code..."):
                try:
                    answer = pipeline.ask(question, path)
                except Exception as error:
                    answer = pipeline.Answer("unavailable", "", error=f"{error}. Is Ollama running?")
            history.add(LOG, upload.name, question, answer.code, answer.status)
            st.session_state.last = (path.name, question, answer)

        last = st.session_state.get("last")
        if last and last[0] == path.name:
            _, asked, answer = last
            st.subheader(asked)
            if answer.status == "ok":
                header, rows = history.as_rows(answer.result)
                table = pd.DataFrame(rows, columns=header)
                st.dataframe(table, hide_index=True)
                if len(table) > 1 and len(header) == 2 and pd.api.types.is_numeric_dtype(table.iloc[:, 1]):
                    st.bar_chart(table, x=header[0], y=header[1])
                st.download_button("Download as a new Excel file",
                                   history.to_xlsx(asked, answer.code, answer.result), "result.xlsx")
            else:
                st.error(f"{answer.status}: {answer.error}")
            st.write(f"Code used (attempts: {answer.attempts})")
            st.code(answer.code or "no code was produced", language="python")

with log_tab:
    rows = history.entries(LOG)
    if rows:
        st.dataframe(pd.DataFrame(rows), hide_index=True)
    else:
        st.info("No questions yet.")
