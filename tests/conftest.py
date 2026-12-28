import shutil
import subprocess

import openpyxl
import pytest

from assistant import sandbox

SALES = [["East", 300], ["South", 120], ["North", 250], ["East", 200], ["South", 180]]


@pytest.fixture
def workbook(tmp_path):
    book = openpyxl.Workbook()
    ws = book.active
    ws.title = "Sales"
    ws.append(["Quarterly sales report"])
    ws.append([])
    ws.append(["region", "amount"])
    for row in SALES:
        ws.append(row)
    path = tmp_path / "sales.xlsx"
    book.save(path)
    tmp_path.chmod(0o755)
    path.chmod(0o644)
    return path


@pytest.fixture(scope="session")
def docker_image():
    ready = shutil.which("docker") and subprocess.run(
        ["docker", "image", "inspect", sandbox.IMAGE], capture_output=True).returncode == 0
    if not ready:
        pytest.skip(f"Docker or image '{sandbox.IMAGE}' is not available")
