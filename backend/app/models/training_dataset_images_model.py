from __future__ import annotations
from decimal import Decimal
from pydantic import Field
from pydantic import UUID4
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from app.models.training_datasets_model import TrainingDatasets
from app.models.images_model import Images


class TrainingDatasetImagesBaseSchema(CustomModel):

    # pk
    id: int

    # Columns
    added_at: datetime.datetime
    clip_score_at_inclusion: Decimal | None = Field(default=None)
    dataset_id: int
    human_rating_at_inclusion: Decimal | None = Field(default=None)
    image_id: UUID4
    total_ratings_at_inclusion: int | None = Field(default=None)


class TrainingDatasetImages(TrainingDatasetImagesBaseSchema):
    """TrainingDatasetImages Schema for Pydantic

    Operational class
    Inherits from TrainingDatasetImagesBaseSchema. Add any customization here.
    """

    # Foreign Keys
    training_dataset: TrainingDatasets | None = Field(default=None)
    image: Images | None = Field(default=None)


class TrainingDatasetImagesInsert(CustomModelInsert):

    # pk
    id: int | None = Field(default=None)  # has default value, auto-generated

    # Field properties:
    # added_at: has default value
    # clip_score_at_inclusion: nullable
    # human_rating_at_inclusion: nullable
    # total_ratings_at_inclusion: nullable

    # Required fields
    dataset_id: int
    image_id: UUID4

    # Optional fields
    added_at: datetime.datetime | None = Field(default=None)
    clip_score_at_inclusion: Decimal | None = Field(default=None)
    human_rating_at_inclusion: Decimal | None = Field(default=None)
    total_ratings_at_inclusion: int | None = Field(default=None)


class TrainingDatasetImagesUpdate(CustomModelUpdate):

    # pk
    id: int | None = Field(default=None)

    # Field properties:
    # added_at: has default value
    # clip_score_at_inclusion: nullable
    # human_rating_at_inclusion: nullable
    # total_ratings_at_inclusion: nullable

    # Optional fields
    added_at: datetime.datetime | None = Field(default=None)
    clip_score_at_inclusion: Decimal | None = Field(default=None)
    dataset_id: int | None = Field(default=None)
    human_rating_at_inclusion: Decimal | None = Field(default=None)
    image_id: UUID4 | None = Field(default=None)
    total_ratings_at_inclusion: int | None = Field(default=None)
