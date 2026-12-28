import io

import openpyxl

from assistant import history


def test_every_query_is_logged_newest_first(tmp_path):
    db = tmp_path / "log.db"
    history.add(db, "a.csv", "q1", "result = 1", "ok")
    history.add(db, "a.csv", "q2", "", "blocked")
    assert [e["status"] for e in history.entries(db)] == ["blocked", "ok"]


def test_export_never_writes_a_formula():
    data = history.to_xlsx("q", "result = 1", {"columns": ["name"], "data": [["=1+1"]]})
    cell = openpyxl.load_workbook(io.BytesIO(data))["Result"]["A6"]
    assert cell.value == "=1+1" and cell.data_type == "s"
