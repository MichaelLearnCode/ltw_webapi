from flask import Blueprint, render_template, request, redirect, url_for
import requests

user_bp = Blueprint("user_bp", __name__)
API_URL = "http://webapi2:5000/api/users"


@user_bp.route("/")
def index():
    try:
        response = requests.get(API_URL)
        users = response.json()
    except:
        users = []
    return render_template("user.html", users=users)


@user_bp.route("/add", methods=["POST"])
def add():
    data = {"name": request.form.get("name"), "role": request.form.get("role")}
    requests.post(API_URL, json=data)
    return redirect(url_for("user_bp.index"))


@user_bp.route("/edit/<int:id>", methods=["POST"])
def edit(id):
    data = {"name": request.form.get("name"), "role": request.form.get("role")}
    requests.put(f"{API_URL}/{id}", json=data)
    return redirect(url_for("user_bp.index"))


@user_bp.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    requests.delete(f"{API_URL}/{id}")
    return redirect(url_for("user_bp.index"))
