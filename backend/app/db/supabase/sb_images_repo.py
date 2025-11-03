from __future__ import annotations
from typing import Optional, List
from pydantic import ValidationError, UUID4
from logging import getLogger

from app.models.images_model import Images, ImagesInsert, ImagesUpdate
from app.db.session import supabase
from app.db.repositories.images_repo import ImagesRepository
from app.models.enum_types import PublicImageStatusEnum

logger = getLogger(__name__)


class SupabaseImagesRepository(ImagesRepository):
    def __init__(self, client=supabase):
        self.client = client
        self.table_name = "images"

    async def get_by_id(self, id: UUID4) -> Optional[Images]:
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("id", id)
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No image found with id: {id}")
            return None

        try:
            image = Images.model_validate(response.data)
            return image
        except ValidationError as e:
            logger.error(f"Error validating image model: {e} for data: {response.data}")
            return None

    async def insert(self, images: ImagesInsert) -> Optional[Images]:
        response = (
            self.client.table(self.table_name)
            .insert(images.model_dump(exclude_none=True, mode="json"))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.error("Insert operation returned no data")
            return None

        try:
            return Images.model_validate(response.data[0])

        except ValidationError as e:
            logger.error(
                f"Error validating inserted image model: {e} for data: {response.data}"
            )
            return None

    async def update(self, id: UUID4, images: ImagesUpdate) -> Optional[Images]:
        response = (
            self.client.table(self.table_name)
            .update(images.model_dump(exclude_none=True, mode="json"))
            .eq("id", id)
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.warning(f"No image found to update with id: {id}")
            return None
        try:
            return Images.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating updated image model: {e} for data: {response.data}"
            )
            return None

    async def delete(self, id: UUID4) -> bool:
        """
        Delete an image by ID. Returns True if successful, False otherwise
        """
        response = self.client.table(self.table_name).delete().eq("id", id).execute()

        return response.data is not None and len(response.data) > 0

    async def get_images_for_species_id(
        self,
        species_id: int,
        status: Optional[PublicImageStatusEnum] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> List[Images]:
        # implement status filtering
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("species_id", species_id)
            .execute()
        )

        if not response.data:
            logger.info(f"No images found for species_id: {species_id}")
            return []

        images = []
        for item in response.data[:limit]:
            try:
                image = Images.model_validate(item)
                images.append(image)
            except ValidationError as e:
                logger.error(f"Error validating image model: {e} for data: {item}")
        return images
