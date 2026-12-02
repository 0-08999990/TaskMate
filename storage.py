import sqlite3
from contextlib import contextmanager

DATABASE = "taskmate.db"


class TaskStorage:

    # Constructor: menginisialisasi database
    def __init__(self, database=DATABASE):
        self._database = database

    # Encapsulation: koneksi database dikelola di dalam class
    @contextmanager
    def _connect(self):
        connection = sqlite3.connect(self._database)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
            connection.commit()
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    # Membuat tabel
    def init_db(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT DEFAULT '',
                    priority TEXT DEFAULT 'Normal',
                    completed INTEGER DEFAULT 0
                )
            """)

    # Mengambil semua tugas
    def get_all_tasks(self):
        with self._connect() as connection:
            cursor = connection.execute(
                "SELECT * FROM tasks ORDER BY id DESC"
            )

            tasks = [dict(row) for row in cursor.fetchall()]
            return tasks

    # Menambahkan tugas
    def add_task(self, title, description, priority):
        with self._connect() as connection:
            connection.execute("""
                INSERT INTO tasks (title, description, priority)
                VALUES (?, ?, ?)
            """, (title, description, priority))

    # Mengedit tugas
    def update_task(self, task_id, title, description, priority):
        with self._connect() as connection:
            connection.execute("""
                UPDATE tasks
                SET title = ?, description = ?, priority = ?
                WHERE id = ?
            """, (title, description, priority, task_id))

    # Menghapus tugas
    def delete_task(self, task_id):
        with self._connect() as connection:
            connection.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

    # Mengubah status tugas
    def toggle_task(self, task_id):
        with self._connect() as connection:
            connection.execute("""
                UPDATE tasks
                SET completed = CASE
                    WHEN completed = 0 THEN 1
                    ELSE 0
                END
                WHERE id = ?
            """, (task_id,))


# Membuat object
storage = TaskStorage()


# Fungsi untuk digunakan oleh app.py

def init_db():
    storage.init_db()


def get_all_tasks():
    return storage.get_all_tasks()


def add_task(title, description, priority):
    storage.add_task(title, description, priority)


def update_task(task_id, title, description, priority):
    storage.update_task(task_id, title, description, priority)


def delete_task(task_id):
    storage.delete_task(task_id)


def toggle_task(task_id):
    storage.toggle_task(task_id)