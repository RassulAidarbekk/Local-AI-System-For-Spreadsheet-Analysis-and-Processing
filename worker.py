"""Runs inside the container: reads a job from stdin, prints one JSON line."""
import contextlib
import io
import json
import sys

import numpy as np
import pandas as pd

from tables import load_tables

MAX_ROWS = 1000


def plain(value):
    if isinstance(value, pd.DataFrame):
        return json.loads(value.head(MAX_ROWS).to_json(orient="split", date_format="iso"))
    if isinstance(value, pd.Series):
        return plain(value.reset_index())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value[:MAX_ROWS]]
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in list(value.items())[:MAX_ROWS]}
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    return str(value)


def main():
    job = json.load(sys.stdin)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            sheets = load_tables(job["path"])
            scope = {"pd": pd, "np": np, "sheets": sheets, "df": next(iter(sheets.values()))}
            exec(job["code"], scope)
        reply = {"ok": True, "result": plain(scope["result"])}
    except BaseException as e:  # report every failure to the host
        reply = {"ok": False, "error": f"{type(e).__name__}: {e}"[:500]}
    print(json.dumps(reply, default=str))


main()
