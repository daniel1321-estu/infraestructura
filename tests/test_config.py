from src.config import load_settings


def test_settings_cargan_sin_secretos():
    s = load_settings(require_secrets=False)
    assert s.rag_k >= 1
    assert 0 < s.rag_max_distance <= 2
