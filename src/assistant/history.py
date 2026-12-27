"""Activity log (FR-12) and export of a result to a new file (FR-10)."""
import io
import sqlite3
from contextlib import closing
from datetime import datetime

import openpyxl

FIELDS = ["time", "file", "question", "code", "status"]


def _db(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS log (time TEXT, file TEXT, question TEXT, code TEXT, status TEXT)")
    return db


def add(path, file, question, code, status):
    with closing(_db(path)) as db, db:
        db.execute("INSERT INTO log VALUES (?,?,?,?,?)",
                   (datetime.now().isoformat(timespec="seconds"), file, question, code, status))


def entries(path):
    with closing(_db(path)) as db:
        return [dict(zip(FIELDS, row)) for row in db.execute("SELECT * FROM log ORDER BY rowid DESC")]


def as_rows(result):
    """Turn a sandbox result into (header, rows)."""
    if isinstance(result, dict) and {"columns", "data"} <= result.keys():
        return result["columns"], result["data"]
    if isinstance(result, dict):
        return ["key", "value"], [[k, v] for k, v in result.items()]
    if isinstance(result, list):
        return ["value"], [[v] for v in result]
    return ["value"], [[result]]


def to_xlsx(question, code, result):
    header, rows = as_rows(result)
    book = openpyxl.Workbook()
    sheet = book.active
    sheet.title = "Result"
    note = [["AI-generated, please check"], ["Question", question], ["Code", code], [], header]
    for row in note + rows:
        sheet.append([v if v is None or isinstance(v, (int, float)) else str(v) for v in row])
    for row in sheet.iter_rows():
        for cell in row:
            if isinstance(cell.value, str):
                cell.data_type = "s"  # text from a file must never become a formula
    out = io.BytesIO()
    book.save(out)
    return out.getvalue()
