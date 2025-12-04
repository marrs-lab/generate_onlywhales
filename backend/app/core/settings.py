from pathlib import Path
from typing import Optional
import os

from pydantic import AliasChoices, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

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

    # App metadata
    project_name: str = "ecoLoop"
    debug: bool = False
    environment: str = "development"

    # Database
    database_url: str

    # Supabase
    supabase_url: str
    supabase_anon_key: str
    supabase_service_role_key: str

    # Storage
    s3_access_key: str
    s3_secret_key: str
    s3_region: str
    s3_endpoint: str

    # API / CORS
    api_v1_prefix: str = "/api/v1"
    allowed_origins: str | list[str] = Field(default="http://localhost:3000")

    @field_validator("allowed_origins", mode="before")
    @classmethod
    def parse_allowed_origins(cls, v):
        """Parse ALLOWED_ORIGINS from comma-separated string or list."""
        if isinstance(v, str):
            # Split by comma and strip whitespace
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

    # Models
    hf_token: Optional[str] = None
    replicate_api_token: Optional[str] = Field(
        default=None,
        validation_alias=AliasChoices("REPLICATE_API_TOKEN", "REPLICATE_TOKEN"),
    )
    model_provider: str = "replicate"
    replicate_model: str = Field(
        default="stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
        description="Replicate model ID (format: owner/name:version or owner/name)",
    )

    # Auth
    auth_secret_key: str = "change-me-in-env"
    auth_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24  # 1 day
    demo_login_email: str = "demo@ecoloop.ai"
    demo_login_password: str = "whales-rock"

    # LoRA Training & Inference Settings - Added 2024-12-01
    # NOTE: Update REPLICATE_WEBHOOK_BASE_URL when deploying to a new domain
    # See backend/WEBHOOK_CONFIG.md for setup instructions
    replicate_webhook_base_url: Optional[str] = Field(
        default="https://ecoloopai-production.up.railway.app",
        description="Base URL for Replicate webhooks (update when deploying to new domain)",
    )
    replicate_webhook_secret: Optional[str] = Field(
        default=None,
        description="Webhook signing secret from Replicate dashboard",
    )
    replicate_username: str = Field(
        default="aryamandalal",
        description="Replicate username for model destinations",
    )

    # Flux LoRA inference models
    flux_dev_lora_model: str = "black-forest-labs/flux-dev-lora"
    flux_schnell_lora_model: str = "black-forest-labs/flux-schnell-lora"

    # Flux trainer - using official Replicate fast trainer (~2 min training time)
    flux_trainer_model: str = "replicate/fast-flux-trainer:f463fbfc97389e10a2f443a8a84b6953b1058eafbf0c9af4d84457ff07cb04db"

    # SDXL trainer - NOTE: SDXL training not well supported, use Flux instead
    # This uses the official stability-ai/sdxl model which has training support
    sdxl_trainer_model: str = "stability-ai/sdxl:7762fd07cf82c948538e41f63f77d685e02b063e37e496e96eefd46c929f9bdc"

    # Training cost estimates (for display purposes)
    flux_training_cost_estimate: float = 1.50
    sdxl_training_cost_estimate: float = 0.70


settings = Settings()
