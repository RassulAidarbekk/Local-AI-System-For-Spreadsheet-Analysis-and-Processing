"""Small presentation helpers. All file content is HTML-escaped."""
import json
import os
import urllib.request
from html import escape
from numbers import Number
from urllib.parse import urlparse

import pandas as pd
import streamlit as st

LOGO = ('<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="5" fill="#526B57"/>'
        '<path d="M5 6h14v12H5zM5 10h14M5 14h14M10 6v12" fill="none" stroke="#fff" stroke-width="1.4"/></svg>')


def html(markup):
    st.markdown(markup, unsafe_allow_html=True)


def header(title, text):
    html(f'<div class="label">Workspace</div><h1 class="title">{title}</h1><p class="dim">{text}</p>')


def is_number(v):
    return isinstance(v, Number) and not isinstance(v, bool)


def show(v):
    if pd.api.types.is_scalar(v) and pd.isna(v):
        return "–"
    return f"{v:.15g}" if isinstance(v, float) else str(v)


def table(columns, rows):
    rows = list(rows)
    numeric = [any(is_number(r[i]) and show(r[i]) != "–" for r in rows) for i in range(len(columns))]
    head = "".join(f'<th class="{"num" if n else ""}">{escape(str(c))}</th>' for c, n in zip(columns, numeric))
    body = ""
    for row in rows:
        cells = ""
        for v in row:
            text = show(v)
            kind = "null" if text == "–" else "num" if is_number(v) else ""
            cells += f'<td class="{kind}" title="{escape(text)}">{escape(text)}</td>'
        body += f"<tr>{cells}</tr>"
    html(f'<div class="grid"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')


@st.cache_data(ttl=20, show_spinner=False)
def model_status():
    """(dot class, text) from a real request to Ollama."""
    host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    model = os.getenv("LLM_MODEL", "qwen2.5-coder:7b")
    try:
        with urllib.request.urlopen(f"{host}/api/tags", timeout=2) as response:
            names = [m["name"] for m in json.load(response)["models"]]
    except Exception:
        return "err", "Ollama not reachable"
    if model in names or f"{model}:latest" in names:
        return "ok", f"Model ready: {model}"
    return "warn", f"Model not installed: {model}"


def local_status():
    host = urlparse(os.getenv("OLLAMA_HOST", "http://localhost:11434")).hostname
    if host in ("localhost", "127.0.0.1", "::1"):
        return "ok", "Local processing enabled"
    return "warn", f"Model server: {host}"
