from abc import ABC, abstractmethod
from typing import Optional, List
from app.models.images_model import Images, ImagesInsert, ImagesUpdate
from backend.app.models.enum_types import PublicImageStatusEnum


class ImagesRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[Images]:
        pass

    @abstractmethod
    async def insert(self, images: ImagesInsert) -> Optional[Images]:
        pass

    @abstractmethod
    async def update(self, id: int, images: ImagesUpdate) -> Optional[Images]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass

    @abstractmethod
    async def get_images_for_species_id(
        self,
        species_id: int,
        status: Optional[PublicImageStatusEnum] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> List[Images]:
        pass
