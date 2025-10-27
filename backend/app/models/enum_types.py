from __future__ import annotations
from enum import Enum

# ENUM TYPES
# These are generated from Postgres user-defined enum types.


class PublicActivityTypeEnum(str, Enum):
    USER_CREATED = "user_created"
    USER_MIGRATED = "user_migrated"
    IMAGE_UPLOADED = "image_uploaded"
    IMAGE_GENERATED = "image_generated"
    IMAGE_CLIP_SCORED = "image_clip_scored"
    IMAGE_RATED = "image_rated"
    IMAGE_APPROVED = "image_approved"
    IMAGE_REJECTED = "image_rejected"
    DATASET_CREATED = "dataset_created"
    MODEL_TRAINED = "model_trained"


class PublicImageStatusEnum(str, Enum):
    PENDING_CLIP = "pending_clip"
    CLIP_PASSED = "clip_passed"
    CLIP_FAILED = "clip_failed"
    IN_RATING = "in_rating"
    APPROVED = "approved"
    REJECTED = "rejected"


class PublicUserRoleEnum(str, Enum):
    ANONYMOUS = "anonymous"
    AUTHENTICATED = "authenticated"
    ADMIN = "admin"
    RESEARCHER = "researcher"
