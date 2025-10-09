import os
import openai

OPENAI_KEY = os.getenv('OPENAI_API_KEY')
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY

def analyze_conflict(text: str) -> dict:
    """
    Analiza texto en busca de señales de conflicto/bullying/exclusión.
    Devuelve un dict con keys: level ('low','medium','high'), reasons, suggestions.
    Si no hay API key, devuelve stub.
    """
    if not OPENAI_KEY:
        # Mock simple
        lowered = text.lower()
        if any(w in lowered for w in ['insulto','idiota','burla','matar','pegar']):
            return {"level": "high", "reasons": ["palabras ofensivas detectadas"], "suggestions": ["Contactar orientador", "Intervención inmediata"]}
        if any(w in lowered for w in ['no me habla','ignora','solo']):
            return {"level": "medium", "reasons": ["posible exclusión social"], "suggestions": ["Observación y diálogo guiado"]}
        return {"level": "low", "reasons": [], "suggestions": ["Monitoreo"]}

    # Con OpenAI (ejemplo)
    prompt = [
        {"role":"system","content":"Eres un analizador que detecta conflicto escolar (bullying, exclusión) y propones nivel y acciones."},
        {"role":"user","content": f"Analiza el siguiente texto y responde JSON con keys: level, reasons, suggestions.\n\nTexto: {text}"}
    ]
    try:
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",  # o el modelo que uses
            messages=prompt,
            max_tokens=300,
            temperature=0.2
        )
        # Intentamos parsear la respuesta que esperamos en JSON.
        content = resp.choices[0].message['content']
        import json
        try:
            parsed = json.loads(content)
            return parsed
        except Exception:
            # fallback: devolver texto en campo suggestions
            return {"level": "unknown", "reasons": [], "suggestions": [content]}
    except Exception as e:
        return {"level": "error", "reasons": [str(e)], "suggestions": []}
