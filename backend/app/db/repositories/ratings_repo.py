from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.ratings_model import Ratings, RatingsInsert, RatingsUpdate


class RatingsRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: UUID4) -> Optional[Ratings]:
        pass

    @abstractmethod
    async def insert(self, rating: RatingsInsert) -> Optional[Ratings]:
        pass

    @abstractmethod
    async def update(self, id: UUID4, rating: RatingsUpdate) -> Optional[Ratings]:
        pass

    @abstractmethod
    async def delete(self, id: UUID4) -> bool:
        pass
