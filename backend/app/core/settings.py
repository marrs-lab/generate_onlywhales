from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from typing import Optional

from app.config import BASE_DIR


class Settings(BaseSettings):
    # loading .env
    model_config = SettingsConfigDict(
        env_file=Path(BASE_DIR, ".env"),
        env_file_encoding="utf-8",
    )

    # App settings
    project_name: str = "ecoLoop"
    debug: bool = False
    environment: str = "development"

    # Database settings
    database_url: Optional[str] = None

    # Supabase settings
    supabase_url: Optional[str] = None
    supabase_anon_key: Optional[str] = None
    supabase_service_role_key: Optional[str] = None

    # S3 Storage settings
    s3_access_key: Optional[str] = None
    s3_secret_key: Optional[str] = None
    s3_region: Optional[str] = None
    s3_endpoint: Optional[str] = None

    # API settings
    api_v1_prefix: str = "/api/v1"

    # CORS settings
    allowed_origins: list = ["http://localhost:3000"]


# Create a global settings instance
settings = Settings()
