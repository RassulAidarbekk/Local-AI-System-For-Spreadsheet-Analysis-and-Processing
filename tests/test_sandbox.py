"""Container tests. They call the sandbox directly, WITHOUT the policy check,
so they show what the container alone stops."""
import hashlib

import pytest

from assistant import pipeline, sandbox

pytestmark = pytest.mark.usefixtures("docker_image")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_correct_result_and_original_unchanged(workbook):
    before = digest(workbook)
    out = sandbox.run("result = df['amount'].sum()", workbook)
    assert (out.status, out.result) == ("ok", 1050), out.error
    assert digest(workbook) == before


def test_end_to_end_with_scripted_model(workbook):
    code = "```python\nresult = df.groupby('region')['amount'].sum().idxmax()\n```"
    answer = pipeline.ask("Best region?", workbook, model=lambda p: code)
    assert (answer.status, answer.result) == ("ok", "East"), answer.error


def test_network_is_blocked(workbook):
    out = sandbox.run("import socket\nsocket.create_connection(('1.1.1.1', 53), 3)\nresult = 1", workbook)
    assert out.status == "error" and "unreachable" in out.error.lower()


def test_endless_loop_is_stopped(workbook):
    assert sandbox.run("while True: pass", workbook, timeout=5).status == "timeout"


def test_memory_bomb_is_stopped(workbook):
    out = sandbox.run("x = bytearray(2 * 1024**3)\nresult = len(x)", workbook, memory_mb=256)
    assert out.status == "killed" or "MemoryError" in out.error


@pytest.mark.parametrize("code", [
    "open('/data/input.xlsx', 'ab').write(b'x')\nresult = 1",
    "open('/opt/new', 'w').write('x')\nresult = 1",
])
def test_cannot_write_to_input_or_image(workbook, code):
    before = digest(workbook)
    assert sandbox.run(code, workbook).status == "error"
    assert digest(workbook) == before


def test_host_files_are_not_visible(workbook, tmp_path):
    secret = tmp_path / "other_user.txt"
    secret.write_text("secret")
    out = sandbox.run(f"result = open({str(secret)!r}).read()", workbook)
    assert out.status == "error" and "FileNotFoundError" in out.error


def test_runs_as_unprivileged_user(workbook):
    assert sandbox.run("import os\nresult = os.getuid()", workbook).result == 65534
