from __future__ import annotations
from pydantic import Field
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate


class TagsBaseSchema(CustomModel):

    # pk
    id: int

    # Columns
    admin_only: bool | None = Field(default=None)
    category: str
    created_at: datetime.datetime
    description: str | None = Field(default=None)
    tag_name: str


class Tags(TagsBaseSchema):
    """## Tags Schema for Pydantic

    Operational class
    Inherits from TagsBaseSchema. Add any customization here.
    """

    pass


class TagsInsert(CustomModelInsert):

    # pk
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # admin_only: nullable, has default value
    # created_at: has default value
    # description: nullable

    # Required fields
    category: str
    tag_name: str

    # Optional fields
    admin_only: bool | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    description: str | None = Field(default=None)


class TagsUpdate(CustomModelUpdate):

    # pk
    id: int | None = Field(default=None)

    # Field properties:
    # admin_only: nullable, has default value
    # created_at: has default value
    # description: nullable

    # Optional fields
    admin_only: bool | None = Field(default=None)
    category: str | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    description: str | None = Field(default=None)
    tag_name: str | None = Field(default=None)
