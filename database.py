import sqlite3
from datetime import datetime
 
DATABASE_NAME = "dashboard.db"
 
 
# Connect to Database
 
def connect_database():
    return sqlite3.connect(DATABASE_NAME)
 
 
# Initialize Database
 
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
 
 
# Validate Dates
 
def validate_date(date_text):
 
    if not date_text:
        return
 
    parsed = datetime.strptime(date_text, "%m-%d-%Y")
 
    if parsed.strftime("%m-%d-%Y") != date_text:
        raise ValueError(
            "Date must use MM-DD-YYYY format."
        )
 
 
# Save Assignment
 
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
 
 
# Load Assignments
 
def database_load_assignments():
 
    with connect_database() as conn:
 
        conn.row_factory = sqlite3.Row
 
        rows = conn.execute("""
            SELECT * FROM assignments
        """).fetchall()
 
        return [dict(row) for row in rows]
 
 
# Delete Assignment
 
def database_delete_assignment(assignment):
 
    with connect_database() as conn:
 
        conn.execute("""
            DELETE FROM assignments
            WHERE id = ?
        """, (
            assignment["id"],
        ))
 
 
# Update Assignment
 
def database_update_assignment(assignment):
 
    validate_date(assignment["due_date"])
 
    with connect_database() as conn:
 
        conn.execute("""
            UPDATE assignments
            SET title = ?,
                subject = ?,
                due_date = ?,
                priority = ?,
                status = ?
            WHERE id = ?
        """, (
            assignment["title"],
            assignment["subject"],
            assignment["due_date"],
            assignment["priority"],
            assignment["status"],
            assignment["id"]
        ))
 
 
# Save Study Session
 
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
 
 
# Load Study Sessions
 
def database_load_sessions():
 
    with connect_database() as conn:
 
        conn.row_factory = sqlite3.Row
 
        rows = conn.execute("""
            SELECT * FROM sessions
        """).fetchall()
 
        return [dict(row) for row in rows]
 
 
# Delete Study Session
 
def database_delete_session(session):
 
    with connect_database() as conn:
 
        conn.execute("""
            DELETE FROM sessions
            WHERE id = ?
        """, (
            session["id"],
        ))
 
 
# Update Study Session
 
def database_update_session(session):
 
    validate_date(session["date"])
 
    with connect_database() as conn:
 
        conn.execute("""
            UPDATE sessions
            SET title = ?,
                date = ?,
                planned_time = ?,
                completed_time = ?,
                status = ?
            WHERE id = ?
        """, (
            session["title"],
            session["date"],
            int(session["planned_time"]),
            int(session["completed_time"]),
            session["status"],
            session["id"]
        ))
 
 
# Initialize Database
 
initialize_database()
