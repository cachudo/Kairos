from flask import Blueprint, request, jsonify
from services.translation_service import translate
from models.language_model import TranslationRecord
from database.db_connection import db

translate_bp = Blueprint('translate_bp', __name__)

@translate_bp.route('/translate', methods=['POST'])
def do_translate():
    payload = request.json or {}
    text = payload.get('text')
    src = payload.get('source', 'es')
    tgt = payload.get('target', 'qu')
    user_id = payload.get('user_id')

    if not text:
        return jsonify({"error":"text required"}), 400

    out = translate(text, source=src, target=tgt)

    rec = TranslationRecord(user_id=user_id, source_text=text, source_lang=src, target_lang=tgt, translated_text=out['translated'])
    db.session.add(rec)
    db.session.commit()

    return jsonify({"translated": out['translated'], "engine": out.get('engine')})
