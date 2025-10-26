from __future__ import annotations
from ipaddress import IPv4Address, IPv6Address
from pydantic import Field, UUID4, Json
from typing import Any
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate
from app.models.enum_types import PublicActivityTypeEnum

from app.models.users_model import Users
from app.models.images_model import Images
from app.models.training_datasets_model import TrainingDatasets
from app.models.model_checkpoints_model import ModelCheckpoints


class ActivityLogBaseSchema(CustomModel):

    # pk
    id: int

    # Columns
    activity_type: PublicActivityTypeEnum
    created_at: datetime.datetime
    dataset_id: int | None = Field(default=None)
    details: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    image_id: UUID4 | None = Field(default=None)
    ip_address: IPv4Address | IPv6Address | None = Field(default=None)
    user_agent: str | None = Field(default=None)
    user_id: UUID4 | None = Field(default=None)


class ActivityLog(ActivityLogBaseSchema):
    """## ActivityLog Schema for Pydantic

    Operational class
    add any customization here
    """

    # fk
    user: Users | None = Field(default=None)
    image: Images | None = Field(default=None)
    training_dataset: TrainingDatasets | None = Field(default=None)
    model_checkpoint: ModelCheckpoints | None = Field(default=None)


class ActivityLogInsert(CustomModelInsert):

    # pk
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # created_at: has default value
    # dataset_id: nullable
    # details: nullable
    # field_model_checkpoint_id: nullable
    # image_id: nullable
    # ip_address: nullable
    # user_agent: nullable
    # user_id: nullable

    # Required fields
    activity_type: PublicActivityTypeEnum

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    dataset_id: int | None = Field(default=None)
    details: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    image_id: UUID4 | None = Field(default=None)
    ip_address: IPv4Address | IPv6Address | None = Field(default=None)
    user_agent: str | None = Field(default=None)
    user_id: UUID4 | None = Field(default=None)


class ActivityLogUpdate(CustomModelUpdate):

    # pk
    id: int | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # dataset_id: nullable
    # details: nullable
    # field_model_checkpoint_id: nullable
    # image_id: nullable
    # ip_address: nullable
    # user_agent: nullable
    # user_id: nullable

    # Optional fields
    activity_type: PublicActivityTypeEnum | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    dataset_id: int | None = Field(default=None)
    details: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    field_model_checkpoint_id: int | None = Field(
        default=None, alias="model_checkpoint_id"
    )
    image_id: UUID4 | None = Field(default=None)
    ip_address: IPv4Address | IPv6Address | None = Field(default=None)
    user_agent: str | None = Field(default=None)
    user_id: UUID4 | None = Field(default=None)
