import os
from openai import OpenAI

# ====================================
# 🌍 Servicio de traducción multilenguaje
# ====================================
api_key = os.getenv("AIML_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None


def translate_texts(texts, target_lang="es"):
    """
    Traduce una lista de textos al idioma especificado usando el modelo GPT-4o-mini.
    
    Parámetros:
        texts (list): Lista de cadenas de texto a traducir.
        target_lang (str): Código ISO del idioma destino (ej. 'en', 'fr', 'ja', 'pt', 'es').

    Retorna:
        list: Lista de textos traducidos.
    """
    try:
        if not client or not api_key:
            print("⚠️ No hay clave API configurada para traducción.")
            return texts

        if not texts:
            return []

        # Construcción del mensaje de traducción
        prompt = (
            f"Traduce los siguientes textos al idioma '{target_lang}'. "
            "Mantén el tono natural y respeta el formato original:\n\n"
        )

        for i, t in enumerate(texts, 1):
            prompt += f"{i}. {t}\n"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Eres un traductor profesional y preciso."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )

        translated_text = response.choices[0].message.content.strip()

        # 🧩 Separar cada línea traducida (por si vienen múltiples frases)
        translated_lines = [
            line.strip("1234567890. ").strip() for line in translated_text.split("\n") if line.strip()
        ]

        # Si solo se devolvió un texto, mantener la correspondencia
        if len(translated_lines) < len(texts):
            translated_lines = [translated_text]

        return translated_lines

    except Exception as e:
        print(f"⚠️ Error en translate_texts: {e}")
        return texts
