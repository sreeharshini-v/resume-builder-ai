from flask import Blueprint, request, session
from services.ai_service import improve_text

ai_bp = Blueprint("ai", __name__)

@ai_bp.route("/api/ai/improve", methods=["POST"])
def improve():
    if not session.get("user_id"): return {"error":"Please log in."},401
    body = request.get_json(silent=True) or {}
    text = (body.get("text") or "").strip()
    task = body.get("task","improve")
    if not text: return {"error":"Please enter some text."},400
    if len(text) > 5000: return {"error":"Text is too long."},400
    try:
        return {"result": improve_text(text, task)}
    except Exception as exc:
        return {"error":str(exc)},500
