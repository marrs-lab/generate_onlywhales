from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from typing import Optional
import os

from app.config import BASE_DIR


def get_env_file() -> str:
    """Determine which env file to use based on TESTING environment variable"""
    testing = os.getenv("TESTING", "false").lower()
    if testing == "true":
        env_file = BASE_DIR / ".env.test"
    else:
        env_file = BASE_DIR / ".env"

    return str(env_file)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=get_env_file(),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # App settings
    project_name: str = "ecoLoop"
    debug: bool = False
    environment: str = "development"

    # Database settings
    database_url: str

    # Supabase settings
    supabase_url: str
    supabase_anon_key: str
    supabase_service_role_key: str

    # S3 Storage settings
    s3_access_key: str
    s3_secret_key: str
    s3_region: str
    s3_endpoint: str

    # API settings
    api_v1_prefix: str = "/api/v1"

    # CORS settings
    allowed_origins: list = ["http://localhost:3000"]

    # ML Model Hosting settings
    hf_token: Optional[str] = None  # HuggingFace API token

    # security
    auth_secret_key: str
    auth_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24  # 1 day


# Create a global settings instance
settings = Settings()  # type: ignore
