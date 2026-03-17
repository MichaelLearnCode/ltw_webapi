from flask import Blueprint, jsonify, request
import sqlite3

storage_bp = Blueprint("storage_bp", __name__)


def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


@storage_bp.route("/", methods=["GET", "POST"])
def handle_storages():
    conn = get_db_connection()

    if request.method == "POST":
        data = request.json
        conn.execute(
            "INSERT INTO storages (name, specs) VALUES (?, ?)",
            (data["name"], data["specs"]),
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Đã thêm thành công"}), 201

    items = conn.execute("SELECT * FROM storages").fetchall()
    conn.close()
    return jsonify([dict(item) for item in items])


@storage_bp.route("/<int:id>", methods=["PUT", "DELETE"])
def handle_storage_detail(id):
    conn = get_db_connection()

    if request.method == "PUT":
        data = request.json
        conn.execute(
            "UPDATE storages SET name = ?, specs = ? WHERE id = ?",
            (data["name"], data["specs"], id),
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Đã cập nhật thành công"})

    if request.method == "DELETE":
        conn.execute("DELETE FROM storages WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Đã xóa thành công"})
