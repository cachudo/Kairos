from services.learning_service import build_relearning_path

def test_build_path_minimal():
    profile = {"subjects": {"matematica": {"covered": 0.4}, "lengua": {"covered": 0.9}}}
    out = build_relearning_path(profile, user_id=1)
    assert "path" in out
    assert isinstance(out['path'], list)
