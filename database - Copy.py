
import sqlite3

# Connect to the database
def connect_db():
    connection = sqlite3.connect("studybuddy.db")
    return connection

# Create database tables
def create_tables():

    connection = connect_db()
    cursor = connection.cursor()

    # Subjects table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    # Tasks table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()


# Add a subject
def add_subject(name):

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO subjects (name) VALUES (?)",
        (name,)
    )

    connection.commit()
    connection.close()


# Get all subjects
def get_subjects():

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM subjects")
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

# Get all tasks
def get_tasks():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    connection.close()
    return tasks


# Add a task
def add_task(task_name):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (task_name) VALUES (?)",
        (task_name,)
    )

    connection.commit()
    connection.close()


# Update task status
def update_task_status(task_id, status):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = ? WHERE id = ?",
        (status, task_id)
    )

    connection.commit()
    connection.close()


# Delete a task
def delete_task(task_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    connection.commit()
    connection.close()
