from backend.config.settings import Settings


def test_comma_separated_cors_origins(monkeypatch) -> None:
    monkeypatch.setenv("CORS_ORIGINS", "http://localhost:5173,https://example.test")
    settings = Settings(_env_file=None)
    assert settings.cors_origins == ["http://localhost:5173", "https://example.test"]


def test_release_debug_value_is_false(monkeypatch) -> None:
    monkeypatch.setenv("DEBUG", "release")
    assert Settings(_env_file=None).debug is False


def test_fast_mode_defaults() -> None:
    settings = Settings(_env_file=None)
    assert settings.fast_mode is True
    assert settings.deepseek_timeout_seconds == 20
    assert settings.deepseek_max_retries == 1
    assert settings.chroma_candidate_limit == 30
