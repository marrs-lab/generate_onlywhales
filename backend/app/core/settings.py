from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from typing import Optional
import os

from app.config import BASE_DIR


class Settings(BaseSettings):
    # loading .env
    if "TESTING" in os.environ and os.environ["TESTING"] == "true":
        model_config = SettingsConfigDict(
            env_file=Path(BASE_DIR, ".env.test"),
            env_file_encoding="utf-8",
        )
    else:
        model_config = SettingsConfigDict(
            env_file=Path(BASE_DIR, ".env"),
            env_file_encoding="utf-8",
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


# Create a global settings instance
settings = Settings()  # type: ignore
