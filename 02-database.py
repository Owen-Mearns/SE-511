import sqlite3
from datetime import datetime

DATABASE_NAME = "dashboard.db"


def connect_database():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():
    with connect_database() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assignments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                subject TEXT,
                due_date TEXT,
                priority TEXT,
                status TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                date TEXT,
                planned_time INTEGER,
                completed_time INTEGER,
                status TEXT
            )
        """)


def validate_date(date_text):
    if not date_text:
        return

    datetime.strptime(date_text, "%m-%d-%Y")

    if datetime.strptime(date_text, "%m-%d-%Y").strftime("%m-%d-%Y") != date_text:
        raise ValueError("Date must use MM-DD-YYYY format.")


# ASSIGNMENTS

def database_save_assignment(assignment):
    validate_date(assignment["due_date"])

    with connect_database() as conn:
        cursor = conn.execute("""
            INSERT INTO assignments
            (title, subject, due_date, priority, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            assignment["title"],
            assignment["subject"],
            assignment["due_date"],
            assignment["priority"],
            assignment["status"]
        ))

        assignment["id"] = cursor.lastrowid


def database_load_assignments():
    with connect_database() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM assignments
        """).fetchall()

        return [dict(row) for row in rows]


def database_delete_assignment(assignment):
    with connect_database() as conn:
        conn.execute("""
            DELETE FROM assignments
            WHERE id = ?
        """, (assignment["id"],))


# STUDY SESSIONS

def database_save_session(session):
    validate_date(session["date"])

    planned_time = int(session["planned_time"])
    completed_time = int(session["completed_time"])

    with connect_database() as conn:
        cursor = conn.execute("""
            INSERT INTO sessions
            (title, date, planned_time, completed_time, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            session["title"],
            session["date"],
            planned_time,
            completed_time,
            session["status"]
        ))

        session["id"] = cursor.lastrowid


def database_load_sessions():
    with connect_database() as conn:
        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM sessions
        """).fetchall()

        return [dict(row) for row in rows]


def database_delete_session(session):
    with connect_database() as conn:
        conn.execute("""
            DELETE FROM sessions
            WHERE id = ?
        """, (session["id"],))


# INITIALIZE DATABASE

initialize_database()