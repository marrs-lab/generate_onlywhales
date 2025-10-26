from __future__ import annotations
from decimal import Decimal
from pydantic import Field, UUID4
import datetime

from app.models.custom_models import CustomModel, CustomModelInsert, CustomModelUpdate
from app.models.enum_types import PublicImageStatusEnum

from app.models.users_model import Users
from app.models.whale_species_model import WhaleSpecies
from app.models.activity_log_model import ActivityLog
from app.models.generated_images_model import GeneratedImages
from app.models.ratings_model import Ratings
from app.models.training_dataset_images_model import TrainingDatasetImages
from app.models.uploaded_images_model import UploadedImages


class ImagesBaseSchema(CustomModel):

    # pk
    id: UUID4

    # Columns
    approved_at: datetime.datetime | None = Field(default=None)
    approved_by: UUID4 | None = Field(default=None)
    approved_for_training: bool | None = Field(default=None)
    average_human_rating: Decimal | None = Field(default=None)
    clip_model_version: str | None = Field(default=None)
    clip_score: Decimal | None = Field(default=None)
    clip_scored_at: datetime.datetime | None = Field(default=None)
    composite_score: Decimal | None = Field(default=None)
    created_at: datetime.datetime
    deleted_at: datetime.datetime | None = Field(default=None)
    file_format: str | None = Field(default=None)
    file_path: str
    file_size_bytes: int | None = Field(default=None)
    height: int | None = Field(default=None)
    image_type: str
    species_id: int | None = Field(default=None)
    status: PublicImageStatusEnum
    total_ratings: int | None = Field(default=None)
    updated_at: datetime.datetime
    user_id: UUID4
    width: int | None = Field(default=None)


class Images(ImagesBaseSchema):
    """## Images Schema for Pydantic

    Operational class
    add any customization here.
    """

    # Foreign Keys
    user: Users | None = Field(default=None)
    whale_specy: WhaleSpecies | None = Field(default=None)
    activity_logs: list[ActivityLog] | None = Field(default=None)
    generated_image: GeneratedImages | None = Field(default=None)
    rating: Ratings | None = Field(default=None)
    training_dataset_image: TrainingDatasetImages | None = Field(default=None)
    uploaded_image: UploadedImages | None = Field(default=None)


class ImagesInsert(CustomModelInsert):

    # pk
    id: UUID4 | None = Field(default=None)

    # Field properties:
    # approved_at: nullable
    # approved_by: nullable
    # approved_for_training: nullable, has default value
    # average_human_rating: nullable
    # clip_model_version: nullable
    # clip_score: nullable
    # clip_scored_at: nullable
    # composite_score: nullable
    # created_at: has default value
    # deleted_at: nullable
    # file_format: nullable
    # file_size_bytes: nullable
    # height: nullable
    # species_id: nullable
    # status: has default value
    # total_ratings: nullable, has default value
    # updated_at: has default value
    # width: nullable

    # Required fields
    file_path: str
    image_type: str
    user_id: UUID4

    # Optional fields
    approved_at: datetime.datetime | None = Field(default=None)
    approved_by: UUID4 | None = Field(default=None)
    approved_for_training: bool | None = Field(default=None)
    average_human_rating: Decimal | None = Field(default=None)
    clip_model_version: str | None = Field(default=None)
    clip_score: Decimal | None = Field(default=None)
    clip_scored_at: datetime.datetime | None = Field(default=None)
    composite_score: Decimal | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    deleted_at: datetime.datetime | None = Field(default=None)
    file_format: str | None = Field(default=None)
    file_size_bytes: int | None = Field(default=None)
    height: int | None = Field(default=None)
    species_id: int | None = Field(default=None)
    status: PublicImageStatusEnum | None = Field(default=None)
    total_ratings: int | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)
    width: int | None = Field(default=None)


class ImagesUpdate(CustomModelUpdate):

    # pk
    id: UUID4 | None = Field(default=None)

    # Field properties:
    # approved_at: nullable
    # approved_by: nullable
    # approved_for_training: nullable, has default value
    # average_human_rating: nullable
    # clip_model_version: nullable
    # clip_score: nullable
    # clip_scored_at: nullable
    # composite_score: nullable
    # created_at: has default value
    # deleted_at: nullable
    # file_format: nullable
    # file_size_bytes: nullable
    # height: nullable
    # species_id: nullable
    # status: has default value
    # total_ratings: nullable, has default value
    # updated_at: has default value
    # width: nullable

    # Optional fields
    approved_at: datetime.datetime | None = Field(default=None)
    approved_by: UUID4 | None = Field(default=None)
    approved_for_training: bool | None = Field(default=None)
    average_human_rating: Decimal | None = Field(default=None)
    clip_model_version: str | None = Field(default=None)
    clip_score: Decimal | None = Field(default=None)
    clip_scored_at: datetime.datetime | None = Field(default=None)
    composite_score: Decimal | None = Field(default=None)
    created_at: datetime.datetime | None = Field(default=None)
    deleted_at: datetime.datetime | None = Field(default=None)
    file_format: str | None = Field(default=None)
    file_path: str | None = Field(default=None)
    file_size_bytes: int | None = Field(default=None)
    height: int | None = Field(default=None)
    image_type: str | None = Field(default=None)
    species_id: int | None = Field(default=None)
    status: PublicImageStatusEnum | None = Field(default=None)
    total_ratings: int | None = Field(default=None)
    updated_at: datetime.datetime | None = Field(default=None)
    user_id: UUID4 | None = Field(default=None)
    width: int | None = Field(default=None)
