from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.whale_species_model import (
    WhaleSpecies,
    WhaleSpeciesInsert,
    WhaleSpeciesUpdate,
)


class WhaleSpeciesRepository(ABC):
    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[WhaleSpecies]:
        pass

    @abstractmethod
    async def insert(self, whale_species: WhaleSpeciesInsert) -> Optional[WhaleSpecies]:
        pass

    @abstractmethod
    async def update(
        self, species_id: int, species: WhaleSpeciesUpdate
    ) -> Optional[WhaleSpecies]:
        pass

    @abstractmethod
    async def delete(self, species_id: int) -> bool:
        pass
