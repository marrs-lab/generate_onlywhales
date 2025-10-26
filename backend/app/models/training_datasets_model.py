from __future__ import annotations
from decimal import Decimal
from pydantic import Field, UUID4
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from app.models.whale_species_model import WhaleSpecies
from app.models.users_model import Users
from app.models.activity_log_model import ActivityLog
from app.models.training_dataset_images_model import TrainingDatasetImages


class TrainingDatasetsBaseSchema(CustomModel):

    # pk
    id: int

    # Columns
    created_at: datetime.datetime
    created_by: UUID4 | None = Field(default=None)
    dataset_name: str
    description: str | None = Field(default=None)
    finalized_at: datetime.datetime | None = Field(default=None)
    is_finalized: bool | None = Field(default=None)
    min_clip_score: Decimal | None = Field(default=None)
    min_human_rating: Decimal | None = Field(default=None)
    min_total_ratings: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    total_generated_images: int
    total_images: int
    total_uploaded_images: int
    version: str


class TrainingDatasets(TrainingDatasetsBaseSchema):
    """## TrainingDatasets Schema for Pydantic

    Operational class
    Inherits from TrainingDatasetsBaseSchema. Add any customization here.
    """

    # Foreign Keys
    whale_specy: WhaleSpecies | None = Field(default=None)
    user: Users | None = Field(default=None)
    activity_logs: list[ActivityLog] | None = Field(default=None)
    training_dataset_image: TrainingDatasetImages | None = Field(default=None)


class TrainingDatasetsInsert(CustomModelInsert):

    # Primary Keys
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # created_at: has default value
    # created_by: nullable
    # description: nullable
    # finalized_at: nullable
    # is_finalized: nullable, has default value
    # min_clip_score: nullable
    # min_human_rating: nullable
    # min_total_ratings: nullable
    # species_id: nullable
    # total_generated_images: has default value
    # total_images: has default value
    # total_uploaded_images: has default value

    # Required fields
    dataset_name: str
    version: str

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    created_by: UUID4 | None = Field(default=None)
    description: str | None = Field(default=None)
    finalized_at: datetime.datetime | None = Field(default=None)
    is_finalized: bool | None = Field(default=None)
    min_clip_score: Decimal | None = Field(default=None)
    min_human_rating: Decimal | None = Field(default=None)
    min_total_ratings: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    total_generated_images: int | None = Field(default=None)
    total_images: int | None = Field(default=None)
    total_uploaded_images: int | None = Field(default=None)


class TrainingDatasetsUpdate(CustomModelUpdate):

    # Primary Keys
    id: int | None = Field(default=None)

    # Field properties:
    # created_at: has default value
    # created_by: nullable
    # description: nullable
    # finalized_at: nullable
    # is_finalized: nullable, has default value
    # min_clip_score: nullable
    # min_human_rating: nullable
    # min_total_ratings: nullable
    # species_id: nullable
    # total_generated_images: has default value
    # total_images: has default value
    # total_uploaded_images: has default value

    # Optional fields
    created_at: datetime.datetime | None = Field(default=None)
    created_by: UUID4 | None = Field(default=None)
    dataset_name: str | None = Field(default=None)
    description: str | None = Field(default=None)
    finalized_at: datetime.datetime | None = Field(default=None)
    is_finalized: bool | None = Field(default=None)
    min_clip_score: Decimal | None = Field(default=None)
    min_human_rating: Decimal | None = Field(default=None)
    min_total_ratings: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    total_generated_images: int | None = Field(default=None)
    total_images: int | None = Field(default=None)
    total_uploaded_images: int | None = Field(default=None)
    version: str | None = Field(default=None)
