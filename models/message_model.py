# models/message_model.py
from database.db_connection import db
from datetime import datetime

class Message(db.Model):
    """
    Modelo que representa los mensajes analizados por el sistema
    (usados por el módulo Mediador Escolar con IA).
    """
    __tablename__ = 'messages'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    content = db.Column(db.String(500), nullable=False)
    emotion = db.Column(db.String(50))  # resultado de análisis emocional (ej: 'positivo', 'negativo')
    meta_info = db.Column(db.JSON)      # datos adicionales como palabras clave o nivel de conflicto
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, user_id, content, emotion=None, meta_info=None):
        """
        Inicializa un nuevo mensaje.
        """
        self.user_id = user_id
        self.content = content
        self.emotion = emotion
        self.meta_info = meta_info

    def to_dict(self):
        """
        Convierte el modelo a un diccionario para enviar como JSON.
        """
        return {
            'id': self.id,
            'user_id': self.user_id,
            'content': self.content,
            'emotion': self.emotion,
            'meta_info': self.meta_info,
            'created_at': self.created_at.isoformat()
        }

    def __repr__(self):
        return f"<Message {self.id} - User {self.user_id}: {self.content[:30]}>"
