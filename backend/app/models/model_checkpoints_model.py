from __future__ import annotations
from pydantic import Field, UUID4, Json
from typing import Any
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from app.models.whale_species_model import WhaleSpecies
from app.models.users_model import Users
from app.models.activity_log_model import ActivityLog


class ModelCheckpointsBaseSchema(CustomModel):

    # pk
    id: int

    # Columns
    checkpoint_path: str
    created_at: datetime.datetime
    created_by: UUID4 | None = Field(default=None)
    field_model_name: str = Field(alias="model_name")
    is_active: bool | None = Field(default=None)
    metrics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    notes: str | None = Field(default=None)
    parent_checkpoint_id: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    training_dataset_id: int | None = Field(default=None)
    version: str


class ModelCheckpoints(ModelCheckpointsBaseSchema):
    """## ModelCheckpoints Schema for Pydantic

    Operational class
    add any customization here.
    """

    # Foreign Keys
    whale_specy: WhaleSpecies | None = Field(default=None)
    model_checkpoints: ModelCheckpoints | None = Field(default=None)
    user: Users | None = Field(default=None)
    activity_logs: list[ActivityLog] | None = Field(default=None)


class ModelCheckpointsInsert(CustomModelInsert):

    # pk
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # created_at: has default value
    # created_by: nullable
    # is_active: nullable, has default value
    # metrics: nullable
    # notes: nullable
    # parent_checkpoint_id: nullable
    # species_id: nullable
    # training_dataset_id: nullable

    # Required fields
    checkpoint_path: str
    field_model_name: str = Field(alias="model_name")
    version: str

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    created_by: UUID4 | None = Field(default=None)
    is_active: bool | None = Field(default=None)
    metrics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    notes: str | None = Field(default=None)
    parent_checkpoint_id: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    training_dataset_id: int | None = Field(default=None)


class ModelCheckpointsUpdate(CustomModelUpdate):

    # pk
    id: int | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # created_by: nullable
    # is_active: nullable, has default value
    # metrics: nullable
    # notes: nullable
    # parent_checkpoint_id: nullable
    # species_id: nullable
    # training_dataset_id: nullable

    # Optional fields
    checkpoint_path: str | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    created_by: UUID4 | None = Field(default=None)
    field_model_name: str | None = Field(default=None, alias="model_name")
    is_active: bool | None = Field(default=None)
    metrics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    notes: str | None = Field(default=None)
    parent_checkpoint_id: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    training_dataset_id: int | None = Field(default=None)
    version: str | None = Field(default=None)
