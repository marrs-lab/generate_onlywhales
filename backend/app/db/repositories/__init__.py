# abstract interface for Data Layer

from app.db.repositories.activity_log_repo import ActivityLogRepository
from app.db.repositories.generated_images_repo import GeneratedImagesRepository
from app.db.repositories.images_repo import ImagesRepository
from app.db.repositories.model_checkpoints_repo import ModelCheckpointsRepository
from app.db.repositories.prompts_repo import PromptsRepository
from app.db.repositories.ratings_repo import RatingsRepository
from app.db.repositories.tags_repo import TagsRepository
from app.db.repositories.training_dataset_images_repo import (
    TrainingDatasetImagesRepository,
)
from app.db.repositories.training_datasets_repo import TrainingDatasetsRepository
from app.db.repositories.uploaded_images_repo import UploadedImagesRepository
from app.db.repositories.users_repo import UsersRepository
from app.db.repositories.whale_species_repo import WhaleSpeciesRepository

__all__ = [
    "ActivityLogRepository",
    "GeneratedImagesRepository",
    "ImagesRepository",
    "ModelCheckpointsRepository",
    "PromptsRepository",
    "RatingsRepository",
    "TagsRepository",
    "TrainingDatasetImagesRepository",
    "TrainingDatasetsRepository",
    "UploadedImagesRepository",
    "UsersRepository",
    "WhaleSpeciesRepository",
]
