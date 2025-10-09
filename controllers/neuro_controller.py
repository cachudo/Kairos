from flask import Blueprint, request, jsonify
from services.emotion_service import analyze_image_attention

neuro_bp = Blueprint('neuro_bp', __name__)

@neuro_bp.route('/analyze_frame', methods=['POST'])
def analyze_frame():
    payload = request.json or {}
    image_b64 = payload.get('image_b64')
    user_id = payload.get('user_id')
    if not image_b64:
        return jsonify({"error": "image_b64 required"}), 400

    result = analyze_image_attention(image_b64, user_id=user_id)
    return jsonify(result)
