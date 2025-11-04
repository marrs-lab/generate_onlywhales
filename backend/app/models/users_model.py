from __future__ import annotations
from pydantic import Field, UUID4
from typing import TYPE_CHECKING
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate
from app.models.enum_types import PublicUserRoleEnum

if TYPE_CHECKING:
    from app.models import (
        ActivityLog,
        Images,
        ModelCheckpoints,
        Prompts,
        Ratings,
        TrainingDatasets,
    )


class UsersBaseSchema(CustomModel):
    # Primary Key (fk to auth.users)
    id: UUID4

    # Columns
    anonymous_identifier: str | None = Field(default=None)
    bio: str | None = Field(default=None)
    created_at: datetime.datetime
    last_login: datetime.datetime | None = Field(default=None)
    organization: str | None = Field(default=None)
    role: PublicUserRoleEnum
    updated_at: datetime.datetime
    username: str | None = Field(default=None)


class Users(UsersBaseSchema):
    """## Users Schema for Pydantic

    Operational class
    Inherits from UsersBaseSchema. Add any customization here.
    """

    # Relationships
    activity_logs: list[ActivityLog] | None = Field(default=None)
    images: list[Images] | None = Field(default=None)
    model_checkpoints: list[ModelCheckpoints] | None = Field(default=None)
    prompts: list[Prompts] | None = Field(default=None)
    rating: Ratings | None = Field(default=None)
    training_datasets: list[TrainingDatasets] | None = Field(default=None)


class UsersInsert(CustomModelInsert):
    """UsersInsert Schema

    Note: id must match an existing auth.users(id) as it's a foreign key.
    handle_new_user() automatically creates users records for new auth users
    """

    id: UUID4

    # Optional fields
    anonymous_identifier: str | None = Field(default=None)
    bio: str | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    last_login: datetime.datetime | None = Field(default=None)
    organization: str | None = Field(default=None)
    role: PublicUserRoleEnum | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)
    username: str | None = Field(default=None)


class UsersUpdate(CustomModelUpdate):
    """UsersUpdate Schema

    Used to update extended user profile information.
    """

    # Primary Key (cannot be updated)
    id: UUID4 | None = Field(default=None)

    # Field properties:
    # anonymous_identifier: nullable
    # bio: nullable
    # created_at: has default value
    # last_login: nullable
    # organization: nullable
    # role: has default value
    # updated_at: has default value
    # username: nullable

    # Optional fields
    anonymous_identifier: str | None = Field(default=None)
    bio: str | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    last_login: datetime.datetime | None = Field(default=None)
    organization: str | None = Field(default=None)
    role: PublicUserRoleEnum | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)
    username: str | None = Field(default=None)
