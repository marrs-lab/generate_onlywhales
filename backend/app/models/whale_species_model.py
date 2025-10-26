from __future__ import annotations
from decimal import Decimal
from enum import Enum
from ipaddress import IPv4Address, IPv6Address
from pydantic import BaseModel
from pydantic import Field
from pydantic import UUID4
from typing import Any
from typing import Any
from pydantic import Json
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from app.models.images_model import Images
from app.models.model_checkpoints_model import ModelCheckpoints
from app.models.prompts_model import Prompts
from app.models.training_datasets_model import TrainingDatasets


class WhaleSpeciesBaseSchema(CustomModel):

    # Primary Keys
    id: int

    # Columns
    characteristics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    common_name: str
    created_at: datetime.datetime
    description: str | None = Field(default=None)
    family: str | None = Field(default=None)
    genus: str | None = Field(default=None)
    scientific_name: str
    updated_at: datetime.datetime


class WhaleSpecies(WhaleSpeciesBaseSchema):
    """## WhaleSpecies Schema for Pydantic

    Operational class
    Inherits from WhaleSpeciesBaseSchema. Add any customization here.
    """

    # Foreign Keys
    images: list[Images] | None = Field(default=None)
    model_checkpoints: list[ModelCheckpoints] | None = Field(default=None)
    prompts: list[Prompts] | None = Field(default=None)
    training_datasets: list[TrainingDatasets] | None = Field(default=None)


class WhaleSpeciesInsert(CustomModelInsert):

    # Primary Keys
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # characteristics: nullable
    # created_at: has default value
    # description: nullable
    # family: nullable
    # genus: nullable
    # updated_at: has default value

    # Required fields
    common_name: str
    scientific_name: str

    # Optional fields
    characteristics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    description: str | None = Field(default=None)
    family: str | None = Field(default=None)
    genus: str | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)


class WhaleSpeciesUpdate(CustomModelUpdate):

    # Primary Keys
    id: int | None = Field(default=None)

    # Field properties:
    # characteristics: nullable
    # created_at: has default value
    # description: nullable
    # family: nullable
    # genus: nullable
    # updated_at: has default value

    # Optional fields
    characteristics: dict | list[dict] | list[Any] | Json | None = Field(default=None)
    common_name: str | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    description: str | None = Field(default=None)
    family: str | None = Field(default=None)
    genus: str | None = Field(default=None)
    scientific_name: str | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)
