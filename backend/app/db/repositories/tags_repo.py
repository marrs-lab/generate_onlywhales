from abc import ABC, abstractmethod
from typing import Optional
from app.models.tags_model import Tags, TagsInsert, TagsUpdate


class TagsRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[Tags]:
        pass

    @abstractmethod
    async def insert(self, tag: TagsInsert) -> Optional[Tags]:
        pass

    @abstractmethod
    async def update(self, id: int, tag: TagsUpdate) -> Optional[Tags]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
