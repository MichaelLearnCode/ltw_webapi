from flask import Blueprint, render_template, request, redirect, url_for
import requests

storage_bp = Blueprint("storage_bp", __name__)
API_URL = "http://webapi2:5000/api/storages"


@storage_bp.route("/")
def index():
    try:
        response = requests.get(API_URL)
        laptops = response.json()
    except:
        laptops = []
    return render_template("storage.html", laptops=laptops)


@storage_bp.route("/add", methods=["POST"])
def add():
    data = {"name": request.form.get("name"), "specs": request.form.get("specs")}
    requests.post(API_URL, json=data)
    return redirect(url_for("storage_bp.index"))


@storage_bp.route("/edit/<int:id>", methods=["POST"])
def edit(id):
    data = {"name": request.form.get("name"), "specs": request.form.get("specs")}
    requests.put(f"{API_URL}/{id}", json=data)
    return redirect(url_for("storage_bp.index"))


@storage_bp.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    requests.delete(f"{API_URL}/{id}")
    return redirect(url_for("storage_bp.index"))
