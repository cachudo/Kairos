from flask import Blueprint, request, jsonify
from services.nlp_service import analyze_conflict
from models.message_model import Message
from database.db_connection import db

chat_bp = Blueprint('chat_bp', __name__)

@chat_bp.route('/analyze', methods=['POST'])
def analyze():
    payload = request.json or {}
    text = payload.get('text', '')
    user_id = payload.get('user_id')
    if not text:
        return jsonify({"error": "text is required"}), 400

    analysis = analyze_conflict(text)

    # Guardar mensaje y metadata
    msg = Message(user_id=user_id, role='student', content=text, metadata={"analysis": analysis})
    db.session.add(msg)
    db.session.commit()

    return jsonify({"analysis": analysis})
