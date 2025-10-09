from flask import Blueprint, jsonify
from services.ethics_service import privacy_quiz

ethics_bp = Blueprint('ethics_bp', __name__)

@ethics_bp.route('/quiz', methods=['GET'])
def quiz():
    return jsonify(privacy_quiz())
