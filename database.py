
import sqlite3

# Connect to database
def connect_db():
    return sqlite3.connect("studybuddy.db")


# Create all database tables
def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS timetable (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            topic TEXT NOT NULL,
            study_time TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# SUBJECT FUNCTIONS

def add_subject(name):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO subjects (name) VALUES (?)",
        (name,)
    )
    connection.commit()
    connection.close()


def get_subjects():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM subjects ORDER BY id DESC")
    subjects = cursor.fetchall()
    connection.close()
    return subjects


def delete_subject(subject_id):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM subjects WHERE id = ?",
        (subject_id,)
    )
    connection.commit()
    connection.close()


# TASK FUNCTIONS

def add_task(task_name):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO tasks (task_name) VALUES (?)",
        (task_name,)
    )
    connection.commit()
    connection.close()


def get_tasks():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()
    connection.close()
    return tasks


def update_task_status(task_id, status):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE tasks SET completed = ? WHERE id = ?",
        (status, task_id)
    )
    connection.commit()
    connection.close()


def delete_task(task_id):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )
    connection.commit()
    connection.close()


# TIMETABLE FUNCTIONS

def add_schedule(subject, topic, study_time):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO timetable (subject, topic, study_time)
        VALUES (?, ?, ?)
        """,
        (subject, topic, study_time)
    )
    connection.commit()
    connection.close()


def get_schedules():
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM timetable ORDER BY study_time"
    )
    schedules = cursor.fetchall()
    connection.close()
    return schedules


def update_schedule(schedule_id, subject, topic, study_time):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        """
        UPDATE timetable
        SET subject = ?, topic = ?, study_time = ?
        WHERE id = ?
        """,
        (subject, topic, study_time, schedule_id)
    )
    connection.commit()
    connection.close()


def delete_schedule(schedule_id):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM timetable WHERE id = ?",
        (schedule_id,)
    )
    connection.commit()
    connection.close()
