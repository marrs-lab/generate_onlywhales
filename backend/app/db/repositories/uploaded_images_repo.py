from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.uploaded_images_model import (
    UploadedImages,
    UploadedImagesInsert,
    UploadedImagesUpdate,
)


class UploadedImagesRepository(ABC):
    @abstractmethod
    async def get_by_id(self, image_id: UUID4) -> Optional[UploadedImages]:
        pass

    @abstractmethod
    async def insert(
        self, uploaded_image: UploadedImagesInsert
    ) -> Optional[UploadedImages]:
        pass

    @abstractmethod
    async def update(
        self, image_id: UUID4, uploaded_image: UploadedImagesUpdate
    ) -> Optional[UploadedImages]:
        pass

    @abstractmethod
    async def delete(self, image_id: UUID4) -> bool:
        pass
