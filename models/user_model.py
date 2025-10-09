from database.db_connection import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    role = db.Column(db.String(50))  # 'student', 'teacher', 'counselor'
    language = db.Column(db.String(10), default='es')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    # progress, metadata
    meta = db.Column(db.JSON, default={})

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role,
            "language": self.language
        }
