import pytest
from pydantic import ValidationError

from config import Settings


def test_rejects_missing_api_key(monkeypatch):
    monkeypatch.delenv("API_KEY", raising=False)
    with pytest.raises(ValidationError):
        Settings(telegram_bot_token="test-bot-token", _env_file=None)


def test_rejects_placeholder_api_key():
    with pytest.raises(ValidationError):
        Settings(
            telegram_bot_token="test-bot-token", api_key="change-me", _env_file=None
        )


def test_rejects_short_api_key():
    with pytest.raises(ValidationError):
        Settings(telegram_bot_token="test-bot-token", api_key="short", _env_file=None)


def test_accepts_strong_api_key():
    settings = Settings(
        telegram_bot_token="test-bot-token",
        api_key="a-strong-api-key-0123456789",
        _env_file=None,
    )
    assert settings.api_key == "a-strong-api-key-0123456789"
