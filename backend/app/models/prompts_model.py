from __future__ import annotations
from pydantic import Field
from pydantic import UUID4
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from app.models.users_model import Users
from app.models.whale_species_model import WhaleSpecies


class PromptsBaseSchema(CustomModel):

    # pk
    id: UUID4

    # Columns
    created_at: datetime.datetime
    final_prompt: str
    freeform_text: str | None = Field(default=None)
    is_freeform: bool | None = Field(default=None)
    selected_tags: list[int] | None = Field(default=None)
    species_id: int | None = Field(default=None)
    user_id: UUID4


class Prompts(PromptsBaseSchema):
    """## Prompts Schema for Pydantic

    Operational class
    Inherits from PromptsBaseSchema. Add any customization here.
    """

    # Foreign Keys
    user: Users | None = Field(default=None)
    whale_specy: WhaleSpecies | None = Field(default=None)


class PromptsInsert(CustomModelInsert):

    # pk
    id: UUID4 | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # freeform_text: nullable
    # is_freeform: nullable, has default value
    # selected_tags: nullable
    # species_id: nullable

    # Required fields
    final_prompt: str
    user_id: UUID4

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    freeform_text: str | None = Field(default=None)
    is_freeform: bool | None = Field(default=None)
    selected_tags: list[int] | None = Field(default=None)
    species_id: int | None = Field(default=None)


class PromptsUpdate(CustomModelUpdate):

    # pk
    id: UUID4 | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # freeform_text: nullable
    # is_freeform: nullable, has default value
    # selected_tags: nullable
    # species_id: nullable

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    final_prompt: str | None = Field(default=None)
    freeform_text: str | None = Field(default=None)
    is_freeform: bool | None = Field(default=None)
    selected_tags: list[int] | None = Field(default=None)
    species_id: int | None = Field(default=None)
    user_id: UUID4 | None = Field(default=None)
