"""Load runtime settings for the DocMind API."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Represent environment-backed API settings.

    Attributes:
        app_name: Display name exposed by the API.
        cors_origins: Comma-separated browser origins permitted to call the API.
        default_user_id: Identity used when a local request has no user header.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "DocMind"
    cors_origins: str = "http://localhost:3000"
    default_user_id: str = "demo-user"


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings.

    Returns:
        The process-wide settings instance.
    """
    return Settings()
