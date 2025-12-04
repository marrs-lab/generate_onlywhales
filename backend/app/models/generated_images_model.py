from __future__ import annotations
from decimal import Decimal
from pydantic import Field, UUID4, Json
from typing import TYPE_CHECKING, Any
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

if TYPE_CHECKING:
    from app.models import Images, Prompts


class GeneratedImagesBaseSchema(CustomModel):

    # pk
    image_id: UUID4

    # Columns
    created_at: datetime.datetime
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    generation_batch_id: UUID4
    generation_parameters: dict | list[dict] | list[Any] | Json | None = Field(
        default=None
    )
    guidance_scale: Decimal | None = Field(default=None)
    inference_steps: int | None = Field(default=None)
    prompt_id: UUID4
    seed: int | None = Field(default=None)
    lora_model_id: UUID4 | None = Field(default=None)


class GeneratedImages(GeneratedImagesBaseSchema):
    """## GeneratedImages Schema for Pydantic

    Operational Class
    add any customization here.
    """

    # Foreign Keys
    image: Images | None = Field(default=None)
    prompt: Prompts | None = Field(default=None)


class GeneratedImagesInsert(CustomModelInsert):
    """GeneratedImages Insert Schema"""

    # pk
    image_id: UUID4

    # Field properties:
    # created_at: has default value
    # field_model_checkpoint_id: nullable
    # generation_parameters: nullable
    # guidance_scale: nullable
    # inference_steps: nullable
    # seed: nullable

    # Required fields
    generation_batch_id: UUID4
    prompt_id: UUID4

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    generation_parameters: dict | list[dict] | list[Any] | Json | None = Field(
        default=None
    )
    guidance_scale: Decimal | None = Field(default=None)
    inference_steps: int | None = Field(default=None)
    seed: int | None = Field(default=None)
    lora_model_id: UUID4 | None = Field(default=None)


class GeneratedImagesUpdate(CustomModelUpdate):
    """GeneratedImages Update Schema"""

    # pk
    image_id: UUID4 | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # field_model_checkpoint_id: nullable
    # generation_parameters: nullable
    # guidance_scale: nullable
    # inference_steps: nullable
    # seed: nullable

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    generation_batch_id: UUID4 | None = Field(default=None)
    generation_parameters: dict | list[dict] | list[Any] | Json | None = Field(
        default=None
    )
    guidance_scale: Decimal | None = Field(default=None)
    inference_steps: int | None = Field(default=None)
    prompt_id: UUID4 | None = Field(default=None)
    seed: int | None = Field(default=None)
    lora_model_id: UUID4 | None = Field(default=None)
