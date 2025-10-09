from services.translation_service import translate

def test_translate_sample():
    out = translate("hola", source='es', target='qu')
    assert "translated" in out
