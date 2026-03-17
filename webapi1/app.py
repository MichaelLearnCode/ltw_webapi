from flask import Flask, render_template
from user import user_bp
from storage import storage_bp

app = Flask(__name__)
app.register_blueprint(user_bp, url_prefix="/users")
app.register_blueprint(storage_bp, url_prefix="/storages")


@app.route("/")
def home():
    return render_template("home.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
