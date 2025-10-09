from database.db_connection import db
from datetime import datetime

class TranslationRecord(db.Model):
    __tablename__ = 'translation_records'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    source_text = db.Column(db.Text)
    source_lang = db.Column(db.String(10))
    target_lang = db.Column(db.String(10))
    translated_text = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
