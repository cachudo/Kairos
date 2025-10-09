from database.db_connection import db
from datetime import datetime

class LearningPath(db.Model):
    __tablename__ = 'learning_paths'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=True)
    profile = db.Column(db.JSON, default={})   # historial / competencias
    path = db.Column(db.JSON, default={})      # ruta sugerida
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {"id": self.id, "user_id": self.user_id, "path": self.path}
