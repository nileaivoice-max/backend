from app.core.config import Settings


def test_settings_uses_default_jwt_secret_key_when_not_provided() -> None:
    settings = Settings(_env_file=None)

    assert settings.jwt_secret_key == "dev-secret-change-me"
