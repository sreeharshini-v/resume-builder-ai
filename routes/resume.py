import json
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, abort, send_file
from database.db import get_db
from services.pdf_service import create_pdf
from io import BytesIO

resume_bp = Blueprint("resume", __name__)

def login_required():
    if not session.get("user_id"):
        flash("Please log in first.")
        return False
    return True

@resume_bp.route("/dashboard")
def dashboard():
    if not login_required(): return redirect(url_for("auth.login"))
    resumes = get_db().execute("SELECT id,title,updated_at FROM resumes WHERE user_id=? ORDER BY updated_at DESC",
                               (session["user_id"],)).fetchall()
    return render_template("dashboard.html", resumes=resumes)

@resume_bp.route("/builder", methods=["GET"])
@resume_bp.route("/builder/<int:resume_id>", methods=["GET"])
def builder(resume_id=None):
    if not login_required(): return redirect(url_for("auth.login"))
    resume = None
    if resume_id:
        resume = get_db().execute("SELECT * FROM resumes WHERE id=? AND user_id=?",
                                  (resume_id,session["user_id"])).fetchone()
        if not resume: abort(404)
    return render_template("builder.html", resume=resume)

@resume_bp.route("/api/resumes", methods=["POST"])
def save_resume():
    if not login_required(): return {"error":"Login required"},401
    payload = request.get_json(silent=True) or {}
    title = (payload.get("title") or "My Resume").strip()[:100]
    data = json.dumps(payload.get("data") or {})
    db = get_db()
    rid = payload.get("id")
    if rid:
        cur = db.execute("UPDATE resumes SET title=?,data=?,updated_at=CURRENT_TIMESTAMP WHERE id=? AND user_id=?",
                         (title,data,rid,session["user_id"]))
        if cur.rowcount == 0: return {"error":"Resume not found"},404
    else:
        cur = db.execute("INSERT INTO resumes(user_id,title,data) VALUES(?,?,?)",
                         (session["user_id"],title,data))
        rid = cur.lastrowid
    db.commit()
    return {"message":"Resume saved","id":rid}

@resume_bp.route("/resume/<int:resume_id>/preview")
def preview(resume_id):
    if not login_required(): return redirect(url_for("auth.login"))
    resume = get_db().execute("SELECT * FROM resumes WHERE id=? AND user_id=?",
                              (resume_id,session["user_id"])).fetchone()
    if not resume: abort(404)
    return render_template("preview.html", resume=resume, data=json.loads(resume["data"]))

@resume_bp.route("/resume/<int:resume_id>/pdf")
def download_pdf(resume_id):
    if not login_required(): return redirect(url_for("auth.login"))
    resume = get_db().execute("SELECT * FROM resumes WHERE id=? AND user_id=?",
                              (resume_id,session["user_id"])).fetchone()
    if not resume: abort(404)
    pdf = create_pdf(json.loads(resume["data"]))
    return send_file(BytesIO(pdf), mimetype="application/pdf", as_attachment=True,
                     download_name="my_resume.pdf")
