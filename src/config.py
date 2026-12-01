"""Application configuration loaded from environment variables and a .env file."""

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

MIN_API_KEY_LENGTH = 16
PLACEHOLDER_API_KEYS = {"change-me", "changeme", "your-api-key", "your_api_key"}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    telegram_bot_token: str
    telegram_chat_id: str | None = None
    parse_mode: str = "Markdown"
    api_key: str

    @field_validator("api_key")
    @classmethod
    def validate_api_key(cls, value: str) -> str:
        key = value.strip()
        if key.lower() in PLACEHOLDER_API_KEYS:
            raise ValueError(f"API_KEY must not be a placeholder value such as '{key}'")
        if len(key) < MIN_API_KEY_LENGTH:
            raise ValueError(f"API_KEY must be at least {MIN_API_KEY_LENGTH} characters")
        return key


settings = Settings()
