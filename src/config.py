"""Application configuration loaded from environment variables and a .env file."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    telegram_bot_token: str
    telegram_chat_id: str | None = None
    parse_mode: str = "Markdown"
    api_key: str


settings = Settings()
