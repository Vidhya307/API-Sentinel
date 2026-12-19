
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "reports" / "api_sentinel.db"


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS test_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_tests INTEGER,
            passed INTEGER,
            failed INTEGER,
            timestamp TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bug_reports (
            bug_id TEXT PRIMARY KEY,
            test_name TEXT,
            endpoint TEXT,
            severity TEXT,
            failure_reason TEXT,
            timestamp TEXT,
            review_status TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_execution(total, passed, failed, timestamp):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO test_history
        (total_tests, passed, failed, timestamp)
        VALUES (?, ?, ?, ?)
    """, (total, passed, failed, timestamp))

    connection.commit()
    connection.close()


def save_bugs(bugs):
    connection = get_connection()
    cursor = connection.cursor()

    for bug in bugs:
        cursor.execute("""
            INSERT OR REPLACE INTO bug_reports
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            bug["bug_id"],
            bug["test_name"],
            bug["endpoint"],
            bug["severity"],
            bug["failure_reason"],
            bug["timestamp"],
            bug["review_status"]
        ))

    connection.commit()
    connection.close()
