from services.nlp_service import analyze_conflict

def test_analyze_conflict_stub():
    res = analyze_conflict("Tu eres un idiota, te voy a insultar")
    assert "level" in res
