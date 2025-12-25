# Domain models
from .enum_types import (
    PublicActivityTypeEnum,
    PublicImageStatusEnum,
    PublicUserRoleEnum,
)

# not done
from .custom_models import CustomModel, CustomModelInsert, CustomModelUpdate

from .whale_species_model import WhaleSpecies, WhaleSpeciesInsert, WhaleSpeciesUpdate

from .users_model import Users, UsersInsert, UsersUpdate

from .images_model import Images, ImagesInsert, ImagesUpdate

from .activity_log_model import ActivityLog
from .generated_images_model import (
    GeneratedImages,
    GeneratedImagesInsert,
    GeneratedImagesUpdate,
)
from .model_checkpoints_model import ModelCheckpoints
from .prompts_model import Prompts, PromptsInsert, PromptsUpdate
from .ratings_model import Ratings
from .tags_model import Tags
from .training_dataset_images_model import TrainingDatasetImages
from .training_datasets_model import TrainingDatasets
from .uploaded_images_model import UploadedImages

# Added for LoRA support - 2024-12-01
from .lora_models_model import (
    LoraModels,
    LoraModelsInsert,
    LoraModelsUpdate,
    LoraSourceType,
    LoraModelType,
)
from .training_jobs_model import (
    TrainingJobs,
    TrainingJobsInsert,
    TrainingJobsUpdate,
    TrainingJobStatus,
)

__all__ = [
    # Enums
    "PublicActivityTypeEnum",
    "PublicImageStatusEnum",
    "PublicUserRoleEnum",
    # Base models
    "CustomModel",
    "CustomModelInsert",
    "CustomModelUpdate",
    # Main models
    "WhaleSpecies",
    "WhaleSpeciesInsert",
    "WhaleSpeciesUpdate",
    "Users",
    "UsersInsert",
    "UsersUpdate",
    "Images",
    "ImagesInsert",
    "ImagesUpdate",
    "ActivityLog",
    "GeneratedImages",
    "GeneratedImagesInsert",
    "GeneratedImagesUpdate",
    "ModelCheckpoints",
    "Prompts",
    "PromptsInsert",
    "PromptsUpdate",
    "Ratings",
    "Tags",
    "TrainingDatasetImages",
    "TrainingDatasets",
    "UploadedImages",
    # Added for LoRA support - 2024-12-01
    "LoraModels",
    "LoraModelsInsert",
    "LoraModelsUpdate",
    "LoraSourceType",
    "LoraModelType",
    "TrainingJobs",
    "TrainingJobsInsert",
    "TrainingJobsUpdate",
    "TrainingJobStatus",
]

# Rebuild models to resolve forward references from TYPE_CHECKING
WhaleSpecies.model_rebuild()
Images.model_rebuild()
UploadedImages.model_rebuild()
Users.model_rebuild()
ActivityLog.model_rebuild()
GeneratedImages.model_rebuild()
Prompts.model_rebuild()
# Added for LoRA support - 2024-12-01
LoraModels.model_rebuild()
TrainingJobs.model_rebuild()
