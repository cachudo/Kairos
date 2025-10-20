from flask import Blueprint, request, jsonify, session
from openai import OpenAI
from services.translation_service import translate_texts
import os

chat_bp = Blueprint("chat_bp", __name__)

# ================================
# 🔑 CONFIGURACIÓN DE API
# ================================
api_key = os.getenv("AIML_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


# ================================
# 💬 CHAT CON HISTORIAL + TRADUCCIÓN
# ================================
@chat_bp.route("/", methods=["POST"])
def chat():
    try:
        data = request.json or {}
        user_message = data.get("message", "").strip()
        user_lang = data.get("lang", "es")

        if not client:
            return jsonify({"response": "⚠️ Kairos IA no tiene API Key configurada."}), 500

        # Inicializar historial
        if "chat_history" not in session:
            session["chat_history"] = [
                {
                    "role": "system",
                    "content": (
                        "Eres Kairos IA, un asistente educativo empático, experto en mediación, ética digital y neuroeducación. "
                        "Responde con claridad, calidez y adaptando tu tono al idioma del usuario."
                    ),
                }
            ]

        # 🌍 Si el mensaje está vacío → generar saludo en idioma elegido
        if not user_message:
            greeting_base = "👋 ¡Hola! Soy Kairos IA. ¿En qué puedo ayudarte hoy?"
            greeting_translated = translate_texts([greeting_base], user_lang)
            return jsonify({
                "response": greeting_translated[0] if greeting_translated else greeting_base
            })

        # Traducir entrada del usuario al español
        translated_in = translate_texts([user_message], "es")[0]
        session["chat_history"].append({"role": "user", "content": translated_in})

        # Llamada al modelo GPT-4o-mini
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=session["chat_history"],
            temperature=0.7
        )

        ai_reply_es = completion.choices[0].message.content.strip()

        # Traducir salida al idioma del usuario
        translated_out = translate_texts([ai_reply_es], user_lang)[0]
        session["chat_history"].append({"role": "assistant", "content": ai_reply_es})

        return jsonify({"response": translated_out})

    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({
            "response": f"⚠️ Error interno de Kairos IA: {str(e)}"
        }), 500
