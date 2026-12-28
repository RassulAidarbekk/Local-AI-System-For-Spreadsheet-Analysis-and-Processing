"""Load xlsx/CSV files into pandas tables. Used on the host and inside the sandbox.

PoC level only: one table per sheet, header = the fullest of the first 10 rows.
The source file is opened read-only.
"""
from pathlib import Path

import openpyxl
import pandas as pd


def _to_frame(rows):
    rows = [r for r in rows if any(v not in (None, "") for v in r)]
    if not rows:
        return pd.DataFrame()

    def filled(row):
        return sum(v not in (None, "") for v in row)

    head = max(range(min(10, len(rows))), key=lambda i: filled(rows[i]))
    names = []
    for i, v in enumerate(rows[head]):
        name = str(v).strip() if v not in (None, "") else f"column_{i + 1}"
        while name in names:
            name += "_2"
        names.append(name)
    return pd.DataFrame(rows[head + 1:], columns=names).infer_objects()


def load_tables(path):
    """Return {sheet_name: DataFrame}."""
    path = Path(path)
    if path.suffix.lower() == ".csv":
        return {"data": pd.read_csv(path)}
    if path.suffix.lower() != ".xlsx":
        raise ValueError("Only .xlsx and .csv files are supported")
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        return {ws.title: _to_frame(list(ws.iter_rows(values_only=True))) for ws in book.worksheets}
    finally:
        book.close()


def describe(tables, sample_rows=3, max_cell=60):
    """Short schema plus a few rows. This is all the model ever sees of the file."""
    out = []
    for sheet, df in tables.items():
        out.append({
            "sheet": sheet[:max_cell],
            "rows": len(df),
            "columns": [{"name": str(c)[:max_cell], "type": str(t)} for c, t in df.dtypes.items()],
            "sample": [[str(v)[:max_cell] for v in row] for row in df.head(sample_rows).values.tolist()],
        })
    return out
