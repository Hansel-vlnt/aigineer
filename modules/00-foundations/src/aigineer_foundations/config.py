"""Application configuration using pydantic-settings (12-Factor App)."""

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Konfigurasi aplikasi yang otomatis membaca .env dan env vars."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_env: str = "development"
    log_level: str = "INFO"

    ollama_base_url: str = "http://localhost:11434"
    ollama_default_model: str = "qwen2.5:7b"

    openai_api_key: SecretStr | None = None
    gemini_api_key: SecretStr | None = None
    gemini_default_model: str = "gemini-3.8-flash"

    request_timeout_seconds: float = Field(default=30.0, gt=0.0, le=300.0)
