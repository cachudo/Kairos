from database.db_connection import db
from datetime import datetime

class EmotionRecord(db.Model):
    __tablename__ = 'emotion_records'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    analysis = db.Column(db.JSON)  # resultado de análisis de atención/fatiga
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
