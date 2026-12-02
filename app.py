
from flask import Flask, render_template, request, jsonify
import sqlite3

from storage import (
    init_db,
    get_all_tasks,
    add_task,
    update_task,
    delete_task,
    toggle_task
)

app = Flask(__name__)

# Membuat database
init_db()


@app.route("/")
def home():
    return render_template("index.html")


# API untuk mengambil semua tugas
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    try:
        tasks = get_all_tasks()
        return jsonify(tasks), 200
    except sqlite3.Error:
        return jsonify({"error": "Gagal mengambil data tugas"}), 500


# API untuk menambahkan tugas
@app.route("/api/tasks", methods=["POST"])
def create_task():
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"error": "Data JSON tidak valid"}), 400

        title = data.get("title", "").strip()
        description = data.get("description", "").strip()
        priority = data.get("priority", "Normal")

        if not title:
            return jsonify({"error": "Judul tugas wajib diisi"}), 400

        if priority not in ["Low", "Normal", "High"]:
            return jsonify({"error": "Prioritas tidak valid"}), 400

        add_task(title, description, priority)

        return jsonify({
            "message": "Tugas berhasil ditambahkan"
        }), 201

    except sqlite3.Error:
        return jsonify({"error": "Gagal menyimpan tugas"}), 500


# API untuk mengedit tugas
@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def edit_task(task_id):
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"error": "Data JSON tidak valid"}), 400

        title = data.get("title", "").strip()
        description = data.get("description", "").strip()
        priority = data.get("priority", "Normal")

        if not title:
            return jsonify({"error": "Judul tugas wajib diisi"}), 400

        if priority not in ["Low", "Normal", "High"]:
            return jsonify({"error": "Prioritas tidak valid"}), 400

        if not any(task["id"] == task_id for task in get_all_tasks()):
            return jsonify({"error": "Tugas tidak ditemukan"}), 404

        update_task(task_id, title, description, priority)

        return jsonify({"message": "Tugas berhasil diperbarui"}), 200

    except sqlite3.Error:
        return jsonify({"error": "Gagal memperbarui tugas"}), 500


# API untuk menghapus tugas
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def remove_task(task_id):
    try:
        if not any(task["id"] == task_id for task in get_all_tasks()):
            return jsonify({"error": "Tugas tidak ditemukan"}), 404

        delete_task(task_id)

        return jsonify({"message": "Tugas berhasil dihapus"}), 200

    except sqlite3.Error:
        return jsonify({"error": "Gagal menghapus tugas"}), 500


# API untuk mengubah status tugas
@app.route("/api/tasks/<int:task_id>/toggle", methods=["PATCH"])
def complete_task(task_id):
    try:
        if not any(task["id"] == task_id for task in get_all_tasks()):
            return jsonify({"error": "Tugas tidak ditemukan"}), 404

        toggle_task(task_id)

        return jsonify({"message": "Status tugas berhasil diubah"}), 200

    except sqlite3.Error:
        return jsonify({"error": "Gagal mengubah status tugas"}), 500


# Menangani halaman yang tidak ditemukan
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Halaman tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
