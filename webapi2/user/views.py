from flask import Blueprint, jsonify, request
import sqlite3

user_bp = Blueprint("user_bp", __name__)


def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


@user_bp.route("/", methods=["GET", "POST"])
def handle_users():
    conn = get_db_connection()
    if request.method == "POST":
        data = request.json
        print(f"DEBUG: Backend nhan data user: {data}")  # Thêm dòng này
        conn.execute(
            "INSERT INTO users (name, role) VALUES (?, ?)", (data["name"], data["role"])
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Thành công"}), 201

    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return jsonify([dict(user) for user in users])


@user_bp.route("/<int:id>", methods=["PUT", "DELETE"])
def handle_user_detail(id):
    conn = get_db_connection()

    if request.method == "PUT":
        data = request.json
        conn.execute(
            "UPDATE users SET name = ?, role = ? WHERE id = ?",
            (data["name"], data["role"], id),
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Đã cập nhật thành công"})

    if request.method == "DELETE":
        conn.execute("DELETE FROM users WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Đã xóa thành công"})
