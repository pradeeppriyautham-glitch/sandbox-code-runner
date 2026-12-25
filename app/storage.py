import sqlite3
from datetime import datetime

DB_PATH = "submissions.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            verdict TEXT,
            passed TEXT,
            code TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_submission(verdict: str, passed: str, code: str):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO submissions (verdict, passed, code, created_at) VALUES (?, ?, ?, ?)",
        (verdict, passed, code, datetime.utcnow().isoformat())
    )
    conn.commit()
    conn.close()

def get_submissions(limit: int = 20):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, verdict, passed, created_at FROM submissions ORDER BY id DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]