# Servicio simple de traducción para demo (Español <-> Quechua básico)
# Para producción hay que conectar APIs o modelos entrenados.

SAMPLE_DICT = {
    "es_to_qu": {
        "hola": "rimaykullayki",
        "buenos días": "sumaq p'unchay",
        "gracias": "sulpayki",
        "maestro": "yachachiq",
        "estudiante": "yachaq",
        "hola, ¿cómo estás?": "rimaykullayki, imaynalla kashanki?"
    },
    "qu_to_es": {
        "rimaykullayki": "hola",
        "sumaq p'unchay": "buenos días",
        "sulpayki": "gracias",
    }
}

def translate(text: str, source: str='es', target: str='qu') -> dict:
    key = f"{source}_to_{target}"
    dic = SAMPLE_DICT.get(key, {})
    lowered = text.lower().strip()
    if lowered in dic:
        return {"translated": dic[lowered], "engine": "sample_dict"}
    # fallback: devolver mismo texto etiquetado
    return {"translated": f"[{target}] {text}", "engine": "stub"}
