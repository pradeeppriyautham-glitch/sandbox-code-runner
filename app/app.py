from flask import Flask, request, jsonify
from app.validator import validate_code
from app.executor import run_code
from app.storage import init_db, save_submission, get_submissions

app = Flask(__name__)
init_db()

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "sandbox-code-runner"})

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(silent=True) or {}
    code = data.get("code", "")
    tests = data.get("test_cases", [])

    if not code.strip():
        return jsonify({"verdict": "Invalid Request", "reason": "Code is empty"}), 400
    if not tests:
        return jsonify({"verdict": "Invalid Request", "reason": "No test cases provided"}), 400

    ok, msg = validate_code(code)
    if not ok:
        save_submission("Forbidden", f"0/{len(tests)}", code)
        return jsonify({"verdict": "Forbidden / Invalid Code", "reason": msg}), 403

    passed = 0
    for i, tc in enumerate(tests):
        result = run_code(code, str(tc.get("input", "")))
        if result["verdict"] != "OK":
            verdict = result["verdict"]
            save_submission(verdict, f"{passed}/{len(tests)}", code)
            return jsonify({
                "verdict": verdict,
                "passed": f"{passed}/{len(tests)}",
                "failed_test": i + 1,
                "detail": result.get("stderr", ""),
                "time_ms": result["time_ms"]
            })

        expected = str(tc.get("expected", "")).strip()
        got = result["stdout"].strip()
        if got == expected:
            passed += 1
        else:
            save_submission("Wrong Answer", f"{passed}/{len(tests)}", code)
            return jsonify({
                "verdict": "Wrong Answer",
                "passed": f"{passed}/{len(tests)}",
                "failed_test": i + 1,
                "got": got,
                "expected": expected,
                "time_ms": result["time_ms"]
            })

    save_submission("Accepted", f"{passed}/{len(tests)}", code)
    return jsonify({"verdict": "Accepted", "passed": f"{passed}/{len(tests)}"})

@app.route("/submissions", methods=["GET"])
def submissions():
    return jsonify(get_submissions())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)