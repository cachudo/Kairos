from flask import Blueprint, request, jsonify
from services.learning_service import build_relearning_path

learning_bp = Blueprint('learning_bp', __name__)

@learning_bp.route('/build_path', methods=['POST'])
def build_path():
    payload = request.json or {}
    profile = payload.get('profile', {})
    user_id = payload.get('user_id')
    if not profile:
        return jsonify({"error": "profile required"}), 400
    path = build_relearning_path(profile, user_id=user_id)
    return jsonify(path)
