
import sqlite3

DATABASE = "taskmate.db"


def connect_db():
    return sqlite3.connect(DATABASE)


def init_db():
    try:
        connection = connect_db()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                priority TEXT DEFAULT 'Normal',
                completed INTEGER DEFAULT 0
            )
        """)

        connection.commit()
        connection.close()

    except sqlite3.Error as error:
        print("Database error:", error)


def get_all_tasks():
    connection = connect_db()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return tasks


def add_task(title, description, priority):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tasks (title, description, priority)
        VALUES (?, ?, ?)
    """, (title, description, priority))

    connection.commit()
    connection.close()


def update_task(task_id, title, description, priority):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tasks
        SET title = ?, description = ?, priority = ?
        WHERE id = ?
    """, (title, description, priority, task_id))

    connection.commit()
    connection.close()


def delete_task(task_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    connection.commit()
    connection.close()


def toggle_task(task_id):
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
    """, (task_id,))

    connection.commit()
    connection.close()
