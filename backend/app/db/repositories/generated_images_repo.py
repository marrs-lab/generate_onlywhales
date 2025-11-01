from abc import ABC, abstractmethod
from typing import Optional
from app.models.generated_images_model import (
    GeneratedImages,
    GeneratedImagesInsert,
    GeneratedImagesUpdate,
)


class GeneratedImagesRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[GeneratedImages]:
        pass

    @abstractmethod
    async def insert(self, images: GeneratedImagesInsert) -> Optional[GeneratedImages]:
        pass

    @abstractmethod
    async def update(
        self, id: int, images: GeneratedImagesUpdate
    ) -> Optional[GeneratedImages]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
