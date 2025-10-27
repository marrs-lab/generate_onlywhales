from typing import Optional
from app.db.repositories.whale_species_repo import WhaleSpeciesRepository
from app.models.whale_species_model import (
    WhaleSpecies,
    WhaleSpeciesInsert,
    WhaleSpeciesUpdate,
)
from pydantic import ValidationError
from logging import getLogger
from app.db.session import supabase

logger = getLogger(__name__)


class SupabaseWhaleSpeciesRepository(WhaleSpeciesRepository):
    """
    Supabase implementation of WhaleSpeciesRepository
    """

    def __init__(self):
        self.client = supabase
        self.table_name = "whale_species"

    async def get_by_id(self, id: int) -> Optional[WhaleSpecies]:
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("id", id)
            .single()
            .execute()
        )
        try:
            WhaleSpecies.model_rebuild()
            return WhaleSpecies.model_validate(response.data)
        except ValidationError as e:
            logger.error(
                f"Error validating whale species model: {e} for data: {response.data}"
            )
            return None

    async def update(
        self, species_id: int, species: WhaleSpeciesUpdate
    ) -> Optional[WhaleSpecies]:
        response = (
            self.client.table(self.table_name)
            .update(species.model_dump(exclude_none=True, mode="json"))
            .eq("id", species_id)
            .execute()
        )
        try:
            return WhaleSpecies.model_validate(response.data)
        except ValidationError as e:
            logger.error(
                f"Error updating whale species model: {e} for data: {response.data}"
            )
            return None

    async def insert(self, whale_species: WhaleSpeciesInsert) -> Optional[WhaleSpecies]:
        response = (
            self.client.table(self.table_name)
            .insert(whale_species.model_dump(exclude_none=True, mode="json"))
            .execute()
        )
        try:
            return WhaleSpecies.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating inserted whale species model: {e} for data: {response.data}"
            )
            return None

    async def delete(self, species_id: int) -> bool:
        response = (
            self.client.table(self.table_name).delete().eq("id", species_id).execute()
        )

        return len(response.data) > 0

    async def get_by_name(self, common_name: str) -> Optional[WhaleSpecies]:
        """Get a whale species by common name"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("common_name", common_name)
            .single()
            .execute()
        )
        try:
            return WhaleSpecies.model_validate(response.data)
        except ValidationError as e:
            logger.error(
                f"Error validating whale species model by name: {e} for data: {response.data}"
            )
            return None
