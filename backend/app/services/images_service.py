from typing import List, Optional
from uuid import UUID

from app.models import (
    Images,
    ImagesInsert,
    ImagesUpdate,
    PublicImageStatusEnum,
    WhaleSpecies,
)
from app.db.supabase import SupabaseImagesRepository, SupabaseWhaleSpeciesRepository


class ImagesService:
    def __init__(
        self,
        repository: SupabaseImagesRepository = SupabaseImagesRepository(),
        whale_species_repo: SupabaseWhaleSpeciesRepository = SupabaseWhaleSpeciesRepository(),
    ):
        self.repository = repository
        self.whale_species_repo = whale_species_repo

    async def get_images_by_species(
        self,
        species_id: int,
        status: Optional[PublicImageStatusEnum] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> List[Images]:
        """Get images filtered by species and optional status"""
        images = await self.repository.get_images_for_species_id(
            species_id, status, limit, offset
        )
        return images if images else []

    async def get_images_for_species_name(
        self, common_name: str, amount: int = 4
    ) -> List[Images]:
        """Get images for a specific whale species by common name"""
        species = await self.whale_species_repo.get_by_name(common_name)

        if species and isinstance(species, WhaleSpecies):
            images = await self.get_images_by_species(
                species.id, status=PublicImageStatusEnum.APPROVED, limit=amount
            )
            return images

        return []
