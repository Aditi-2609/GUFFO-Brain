
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve the repository root independently of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[4]


class Settings(BaseSettings):
    # Application
    APP_NAME: str = "GUFFO-Brain"
    APP_ENV: str = "development"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"

    # Database
    DATABASE_URL: str = (
        "postgresql+psycopg://guffo_user:change_me_locally"
        "@localhost:5432/guffo_brain"
    )

    # Observability
    LOG_LEVEL: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
