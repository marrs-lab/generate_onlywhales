from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.model_checkpoints_model import (
    ModelCheckpoints,
    ModelCheckpointsInsert,
    ModelCheckpointsUpdate,
)


class ModelCheckpointsRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[ModelCheckpoints]:
        pass

    @abstractmethod
    async def insert(
        self, model_checkpoint: ModelCheckpointsInsert
    ) -> Optional[ModelCheckpoints]:
        pass

    @abstractmethod
    async def update(
        self, id: int, model_checkpoint: ModelCheckpointsUpdate
    ) -> Optional[ModelCheckpoints]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
