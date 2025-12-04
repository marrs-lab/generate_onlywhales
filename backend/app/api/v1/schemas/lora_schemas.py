"""
Request/response schemas for LoRA API endpoints.
Added for LoRA training and model selection feature - 2024-12-01
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from uuid import UUID


# ============================================================================
# LoRA Models Schemas
# ============================================================================

class LoraModelResponse(BaseModel):
    """Response schema for a LoRA model"""
    id: UUID
    name: str
    description: Optional[str] = None
    trigger_word: Optional[str] = None
    source_type: str  # 'replicate_trained', 'huggingface', 'system_default'
    model_type: str   # 'flux' or 'sdxl'
    weights_url: Optional[str] = None
    external_url: Optional[str] = None
    thumbnail_url: Optional[str] = None
    is_owner: bool = False
    created_at: datetime


class LoraModelsListResponse(BaseModel):
    """Response schema for list of LoRA models"""
    models: List[LoraModelResponse]
    total: int


# ============================================================================
# HuggingFace Validation Schemas
# ============================================================================

class HFValidateRequest(BaseModel):
    """Request to validate a HuggingFace LoRA repository"""
    hf_repo_id: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="HuggingFace repository ID (e.g., 'fofr/flux-80s-cyberpunk')",
        examples=["fofr/flux-80s-cyberpunk", "ostris/ikea-instructions-lora-sdxl"]
    )


class HFValidationResponse(BaseModel):
    """Response from HuggingFace validation"""
    is_valid: bool
    model_type: Optional[str] = None  # 'flux' or 'sdxl'
    suggested_name: Optional[str] = None
    suggested_trigger_word: Optional[str] = None
    weights_file: Optional[str] = None
    error_message: Optional[str] = None
    repo_info: Optional[Dict[str, Any]] = None


class HFImportRequest(BaseModel):
    """Request to import a LoRA model from HuggingFace"""
    hf_repo_id: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="HuggingFace repository ID",
    )
    model_name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Display name for the model",
    )
    trigger_word: Optional[str] = Field(
        None,
        max_length=100,
        description="Trigger word for the model (optional)",
    )
    model_type: str = Field(
        ...,
        description="Model type: 'flux' or 'sdxl'",
    )
    cache_weights: bool = Field(
        False,  # Disabled by default - synchronous download blocks server
        description="Whether to cache weights in storage (disabled for now)",
    )


# ============================================================================
# Training Job Schemas
# ============================================================================

class TrainingJobResponse(BaseModel):
    """Response schema for a training job"""
    id: UUID
    model_name: str
    trigger_word: str
    model_type: str  # 'flux' or 'sdxl'
    status: str  # 'pending', 'uploading', 'queued', 'processing', 'succeeded', 'failed', 'cancelled'
    progress: Optional[float] = None
    error_message: Optional[str] = None
    estimated_cost: Optional[float] = None
    actual_cost: Optional[float] = None
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    output_model_id: Optional[UUID] = None


class TrainingJobsListResponse(BaseModel):
    """Response schema for list of training jobs"""
    jobs: List[TrainingJobResponse]
    total: int


class UploadTrainingImagesResponse(BaseModel):
    """Response after uploading training images"""
    urls: List[str]
    count: int


class StartTrainingRequest(BaseModel):
    """Request to start a new training job"""
    model_name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Name for the trained model",
    )
    trigger_word: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Trigger word for the LoRA (should be unique, e.g., 'MYTRGR42')",
    )
    model_type: str = Field(
        ...,
        description="Model type: 'flux' or 'sdxl'",
    )
    image_urls: List[str] = Field(
        ...,
        min_length=10,
        max_length=20,
        description="URLs of training images (10-20 images required)",
    )


class StartTrainingResponse(BaseModel):
    """Response after starting training"""
    job: TrainingJobResponse
    message: str = "Training job created successfully"


# ============================================================================
# Utility Schemas
# ============================================================================

class ErrorResponse(BaseModel):
    """Generic error response"""
    detail: str
    error_code: Optional[str] = None
