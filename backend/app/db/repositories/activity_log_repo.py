from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.activity_log_model import (
    ActivityLog,
    ActivityLogInsert,
    ActivityLogUpdate,
)


class ActivityLogRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[ActivityLog]:
        pass

    @abstractmethod
    async def insert(self, activity_log: ActivityLogInsert) -> Optional[ActivityLog]:
        pass

    @abstractmethod
    async def update(
        self, id: int, activity_log: ActivityLogUpdate
    ) -> Optional[ActivityLog]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
