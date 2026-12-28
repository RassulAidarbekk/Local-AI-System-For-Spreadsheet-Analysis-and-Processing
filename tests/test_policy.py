import pytest

from assistant.policy import check


def test_normal_analysis_is_allowed():
    assert check("result = df.groupby('region')['amount'].sum().to_dict()") == []


@pytest.mark.parametrize("code", [
    "import os\nresult = 1",
    "from subprocess import run\nresult = 1",
    "result = open('/etc/passwd').read()",
    "result = eval('1+1')",
    "result = ().__class__.__bases__",
    "result = pd.read_csv('http://example.com/x')",
    "df.to_csv('/tmp/x')\nresult = 1",
    "result = pd.io.common.os.getcwd()",
    "result = df.query('amount > 1')",
    "result = getattr(pd, 'io')",
    "x = 1",
    "result = (",
])
def test_dangerous_or_invalid_code_is_blocked(code):
    assert check(code)


def test_replacing_the_loaded_data_is_blocked():
    assert check("df = pd.DataFrame({'amount': [1]})\nresult = df.amount.sum()")
    assert check("sheets = {'data': 1}\nresult = 1")
    assert check("df = sheets['data']\nresult = df.amount.sum()") == []
