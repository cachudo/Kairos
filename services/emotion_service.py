import base64
import io
from PIL import Image
import random
from models.emotion_model import EmotionRecord
from database.db_connection import db

def analyze_image_attention(image_b64: str, user_id=None) -> dict:
    """
    Recibe imagen en base64 (frame de webcam), devuelve resultado simulado
    Si lo quieres real, aquí integrarías MediaPipe/ML.
    """
    try:
        # Decodificar (solo para validar que sea imagen)
        header, encoded = (image_b64.split(",",1) if "," in image_b64 else (None, image_b64))
        img_data = base64.b64decode(encoded)
        Image.open(io.BytesIO(img_data))  # valida formato
    except Exception as e:
        return {"error": "imagen inválida", "detail": str(e)}

    # Mock: generar valores aleatorios creíbles
    result = {
        "attention_score": round(random.uniform(0,1), 2),
        "fatigue_score": round(random.uniform(0,1), 2),
        "advice": "Pausa breve y ejercicio ocular" if random.random() > 0.7 else "Continuar actividad"
    }

    # Guardar registro simple
    rec = EmotionRecord(user_id=user_id, analysis=result)
    db.session.add(rec)
    db.session.commit()

    return result
