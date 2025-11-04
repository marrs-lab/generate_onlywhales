from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.users_model import Users, UsersInsert, UsersUpdate


class UsersRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: UUID4) -> Optional[Users]:
        pass

    @abstractmethod
    async def insert(self, user: UsersInsert) -> Optional[Users]:
        pass

    @abstractmethod
    async def update(self, id: UUID4, user: UsersUpdate) -> Optional[Users]:
        pass

    @abstractmethod
    async def delete(self, id: UUID4) -> bool:
        pass
