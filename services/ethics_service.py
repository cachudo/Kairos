def privacy_quiz():
    """
    Devuelve una pregunta tipo dilema para aprendizaje en privacidad.
    """
    return {
        "question": "Una app pide permiso para acceder a las fotos escolares para 'mejorar la experiencia'. ¿Qué deberías hacer?",
        "options": [
            "Permitir todo para que la app funcione",
            "Revisar y permitir solo lo necesario",
            "No permitir bajo ninguna circunstancia",
            "Compartir la contraseña con el docente"
        ],
        "correct": 1,
        "explanation": "Siempre revisar qué datos pide y permitir solo lo estrictamente necesario."
    }
