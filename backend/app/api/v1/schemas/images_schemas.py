from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from uuid import UUID


class ImageForDisplayResponse(BaseModel):
    id: UUID
    url: str
    description: str | None = None
    created_at: datetime


class ImagesListForModelOverviewResponse(BaseModel):
    images: List[ImageForDisplayResponse]
    total: int


class GenerateImageRequest(BaseModel):
    prompt: Optional[str] = Field(
        None, min_length=1, description="Text prompt for image generation"
    )
    species_name: Optional[str] = Field(None, description="Whale species name")
    selected_tags: Optional[List[int]] = Field(None, description="List of tag IDs")
    is_freeform: bool = Field(True, description="Whether the prompt is freeform text")


class GenerateImageResponse(BaseModel):
    success: bool
    image_url: str = Field(..., description="Public URL of the generated image")
    image_id: UUID = Field(..., description="Database ID of the generated image")
    prompt_id: UUID = Field(..., description="Database ID of the prompt")
    message: Optional[str] = None
