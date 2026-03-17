from flask import Flask
import sqlite3
import os
from user import user_bp
from storage import storage_bp

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    # Tạo bảng users
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            name TEXT, 
            role TEXT
        )
    """
    )

    # Tạo bảng storages
    c.execute(
        """
        CREATE TABLE IF NOT EXISTS storages (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            name TEXT, 
            specs TEXT
        )
    """
    )

    # Thêm dữ liệu mẫu cho Storage nếu trống
    c.execute("SELECT COUNT(*) FROM storages")
    if c.fetchone()[0] == 0:
        c.execute(
            "INSERT INTO storages (name, specs) VALUES (?, ?)",
            ("Laptop ThinkPad T14", "Core i7, 16GB RAM"),
        )

    # Thêm dữ liệu mẫu cho User nếu trống
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        c.execute(
            "INSERT INTO users (name, role) VALUES (?, ?)", ("Admin", "Quản trị viên")
        )

    conn.commit()
    conn.close()
    print("--- Khởi tạo database hoàn tất! ---")


# ĐĂNG KÝ BLUEPRINTS
app.register_blueprint(user_bp, url_prefix="/api/users")
app.register_blueprint(storage_bp, url_prefix="/api/storages")

# GỌI KHỞI TẠO NGAY TẠI ĐÂY (Ngoài khối __main__)
with app.app_context():
    init_db()

if __name__ == "__main__":
    # Khối này chỉ chạy khi bạn gõ `python app.py`
    app.run(host="0.0.0.0", port=5000, debug=True)
