from abc import ABC, abstractmethod
from typing import Optional
from app.models.images_model import Images, ImagesInsert, ImagesUpdate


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
