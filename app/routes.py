from flask import Blueprint, render_template, request, flash
import json
import os

main = Blueprint("main", __name__)

USERS_FILE = os.path.join(os.path.dirname(__file__), "users.json")

def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

@main.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        users = load_users()

        if users['username'] == username and users['password'] == password:
            return f"<h2>Welcome, {username}! 🎉</h2>"
        else:
            flash("Invalid username or password")

    return render_template("login.html")
