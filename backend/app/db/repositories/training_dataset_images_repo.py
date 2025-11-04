from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.training_dataset_images_model import (
    TrainingDatasetImages,
    TrainingDatasetImagesInsert,
    TrainingDatasetImagesUpdate,
)


class TrainingDatasetImagesRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[TrainingDatasetImages]:
        pass

    @abstractmethod
    async def insert(
        self, training_dataset_image: TrainingDatasetImagesInsert
    ) -> Optional[TrainingDatasetImages]:
        pass

    @abstractmethod
    async def update(
        self, id: int, training_dataset_image: TrainingDatasetImagesUpdate
    ) -> Optional[TrainingDatasetImages]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
