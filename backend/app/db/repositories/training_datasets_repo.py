from abc import ABC, abstractmethod
from typing import Optional
from pydantic import UUID4
from app.models.training_datasets_model import (
    TrainingDatasets,
    TrainingDatasetsInsert,
    TrainingDatasetsUpdate,
)


class TrainingDatasetsRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[TrainingDatasets]:
        pass

    @abstractmethod
    async def insert(
        self, training_dataset: TrainingDatasetsInsert
    ) -> Optional[TrainingDatasets]:
        pass

    @abstractmethod
    async def update(
        self, id: int, training_dataset: TrainingDatasetsUpdate
    ) -> Optional[TrainingDatasets]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
