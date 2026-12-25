import subprocess
import sys
import time

def run_code(code: str, stdin_data: str = "", timeout: float = 2.0):
    start = time.perf_counter()
    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-c", code],
            input=stdin_data,
            capture_output=True,
            text=True,
            timeout=timeout,
            cwd="."
        )
        elapsed = round((time.perf_counter() - start) * 1000, 2)
        if proc.returncode != 0:
            return {
                "verdict": "Runtime Error",
                "stdout": proc.stdout.strip(),
                "stderr": proc.stderr.strip()[:300],
                "time_ms": elapsed
            }
        return {
            "verdict": "OK",
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip()[:300],
            "time_ms": elapsed
        }
    except subprocess.TimeoutExpired:
        return {
            "verdict": "Time Limit Exceeded",
            "stdout": "",
            "stderr": "Execution timed out",
            "time_ms": round(timeout * 1000, 2)
        }