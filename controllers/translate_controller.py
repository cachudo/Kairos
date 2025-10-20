# ==========================================
# 🌍 Controlador de Traducción — Kairos IA
# ==========================================
from flask import Blueprint, request, jsonify
from deep_translator import GoogleTranslator

# Blueprint SIN prefijo (el prefijo lo pone app.py)
translate_bp = Blueprint("translate_bp", __name__)

@translate_bp.route("/", methods=["POST"])
def translate_texts():
    """
    Traduce una lista de textos al idioma destino especificado.
    Espera un JSON: { "texts": ["Hola", "Mundo"], "lang": "en" }
    Devuelve: { "translations": ["Hello", "World"] }
    """
    data = request.get_json(force=True)
    texts = data.get("texts", [])
    target_lang = data.get("lang", "es")

    if not texts or not isinstance(texts, list):
        return jsonify({"translations": []}), 200

    translations = []
    for text in texts:
        try:
            translated = GoogleTranslator(source="auto", target=target_lang).translate(text)
            translations.append(translated)
        except Exception as e:
            print(f"⚠️ Error traduciendo '{text}': {e}")
            translations.append(text)

    return jsonify({"translations": translations}), 200
