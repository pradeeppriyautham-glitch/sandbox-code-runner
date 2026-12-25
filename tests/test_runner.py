from app.validator import validate_code
from app.executor import run_code

def test_allow_math_import():
    ok, _ = validate_code("import math\nprint(int(math.sqrt(25)))")
    assert ok is True

def test_block_os_import():
    ok, msg = validate_code("import os\nprint('hack')")
    assert ok is False
    assert "Blocked import" in msg

def test_block_eval():
    ok, _ = validate_code("eval('1+1')")
    assert ok is False

def test_execute_simple_addition():
    res = run_code("a, b = map(int, input().split())\nprint(a + b)", "2 3")
    assert res["verdict"] == "OK"
    assert res["stdout"] == "5"

def test_timeout_infinite_loop():
    res = run_code("while True: pass", "", timeout=1.0)
    assert res["verdict"] == "Time Limit Exceeded"

def test_runtime_error():
    res = run_code("print(1/0)")
    assert res["verdict"] == "Runtime Error"