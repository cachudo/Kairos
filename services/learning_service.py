from models.learning_path_model import LearningPath
from database.db_connection import db

def build_relearning_path(profile: dict, user_id=None) -> dict:
    """
    Construye una ruta simple basada en 'profile' con keys: grades, topics_missing (ejemplo).
    Retorna objeto con pasos priorizados.
    Esta es una versión simple para el MVP.
    """
    # Ejemplo de profile:
    # {"level":"3ro primaria", "subjects": {"matematica": {"covered": 0.6}, "lengua": {"covered": 0.8}}}
    subjects = profile.get('subjects', {})
    steps = []
    for subj, meta in subjects.items():
        covered = meta.get('covered', 0)
        if covered < 0.7:
            steps.append({
                "subject": subj,
                "priority": round(1 - covered, 2),
                "activities": [
                    f"Repaso básico de {subj}",
                    f"Evaluación diagnóstica de {subj}",
                    f"Serie de ejercicios prácticos de 20 min"
                ]
            })
    steps_sorted = sorted(steps, key=lambda x: x['priority'], reverse=True)
    result = {"user_id": user_id, "path": steps_sorted}
    # Guardar
    lp = LearningPath(user_id=user_id, profile=profile, path=steps_sorted)
    db.session.add(lp)
    db.session.commit()
    return result
