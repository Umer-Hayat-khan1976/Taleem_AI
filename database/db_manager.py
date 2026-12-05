import sqlite3
from pathlib import Path
from datetime import datetime
import json

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "taleemai.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                topic TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                correct INTEGER NOT NULL,
                incorrect INTEGER NOT NULL,
                percentage REAL NOT NULL,
                review_json TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS study_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                title TEXT NOT NULL,
                plan_json TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS learning_activity (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                activity_type TEXT NOT NULL,
                title TEXT NOT NULL
            )
        """)


def save_quiz_result(result):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO quiz_results
            (created_at, topic, difficulty, total_questions, correct, incorrect, percentage, review_json)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                datetime.now().isoformat(timespec="seconds"),
                result["topic"], result["difficulty"], result["total_questions"],
                result["correct"], result["incorrect"], result["percentage"],
                json.dumps(result["review"], ensure_ascii=False),
            ),
        )
        conn.execute(
            "INSERT INTO learning_activity (created_at, activity_type, title) VALUES (?, ?, ?)",
            (datetime.now().isoformat(timespec="seconds"), "Mock examination", result["topic"]),
        )


def save_study_plan(title, plan_json):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO study_plans (created_at, title, plan_json) VALUES (?, ?, ?)",
            (datetime.now().isoformat(timespec="seconds"), title, json.dumps(plan_json, ensure_ascii=False)),
        )
        conn.execute(
            "INSERT INTO learning_activity (created_at, activity_type, title) VALUES (?, ?, ?)",
            (datetime.now().isoformat(timespec="seconds"), "Study plan", title),
        )


def save_activity(activity_type, title):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO learning_activity (created_at, activity_type, title) VALUES (?, ?, ?)",
            (datetime.now().isoformat(timespec="seconds"), activity_type, title),
        )


def get_dashboard_stats():
    with get_connection() as conn:
        row = conn.execute("""
            SELECT COUNT(*) AS attempts, COALESCE(AVG(percentage), 0) AS average_score
            FROM quiz_results
        """).fetchone()
        plans = conn.execute("SELECT COUNT(*) AS count FROM study_plans").fetchone()["count"]
        activity = conn.execute("SELECT COUNT(*) AS count FROM learning_activity").fetchone()["count"]
    return {
        "attempts": row["attempts"],
        "average_score": round(row["average_score"], 1),
        "plans": plans,
        "activity": activity,
    }


def get_recent_activity(limit=8):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT created_at, activity_type, title FROM learning_activity ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(row) for row in rows]


def get_quiz_history():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT created_at, topic, difficulty, total_questions, correct, percentage "
            "FROM quiz_results ORDER BY id ASC"
        ).fetchall()
    return [dict(row) for row in rows]


def get_quiz_review(result_id):
    with get_connection() as conn:
        row = conn.execute("SELECT review_json FROM quiz_results WHERE id = ?", (result_id,)).fetchone()
    return json.loads(row["review_json"]) if row else []
