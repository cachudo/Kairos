from services.ethics_service import privacy_quiz

def test_quiz_keys():
    q = privacy_quiz()
    assert "question" in q and "options" in q
