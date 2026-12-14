from flask import Blueprint, render_template

pages = Blueprint("pages", __name__)

@pages.route("/login")
def login_page():
    return render_template("login.html")

@pages.route("/register")
def register_page():
    return render_template("register.html")

@pages.route("/dashboard")
def dashboard_page():
    return render_template("dashboard.html")

@pages.route("/admin")
def admin_page():
    return render_template("admin.html")