from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name, email, password = (request.form.get(x, "").strip() for x in ("name","email","password"))
        if not name or not email or len(password) < 8:
            flash("Enter your name, a valid email and a password with at least 8 characters.")
            return render_template("register.html")
        try:
            db = get_db()
            cur = db.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)",
                             (name,email,generate_password_hash(password)))
            db.commit()
            session["user_id"], session["user_name"] = cur.lastrowid, name
            return redirect(url_for("resume.dashboard"))
        except Exception:
            flash("That email may already be registered.")
    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = get_db().execute("SELECT * FROM users WHERE email=?", (request.form.get("email","").strip(),)).fetchone()
        if user and check_password_hash(user["password_hash"], request.form.get("password","")):
            session["user_id"], session["user_name"] = user["id"], user["name"]
            return redirect(url_for("resume.dashboard"))
        flash("Incorrect email or password.")
    return render_template("login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))
