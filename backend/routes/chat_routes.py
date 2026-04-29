# backend/routes/chat_routes.py

from flask import Blueprint, request, jsonify
from utils.ai_router import get_ai_reply

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"reply": "Please type a message."}), 400

        reply = get_ai_reply(message)

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": str(e)}), 500