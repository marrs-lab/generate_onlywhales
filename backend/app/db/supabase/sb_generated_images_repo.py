from __future__ import annotations
from typing import Optional
from pydantic import ValidationError
from logging import getLogger

from app.db.session import supabase
from app.models.generated_images_model import (
    GeneratedImages,
    GeneratedImagesInsert,
    GeneratedImagesUpdate,
)
from app.db.repositories.generated_images_repo import GeneratedImagesRepository

logger = getLogger(__name__)


class SupabaseGeneratedImagesRepository(GeneratedImagesRepository):
    def __init__(self, client=supabase):
        self.client = client
        self.table_name = "generated_images"

    async def get_by_id(self, image_id: int) -> Optional[GeneratedImages]:
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("image_id", image_id)
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No generated image found with image_id: {image_id}")
            return None

        try:
            image = GeneratedImages.model_validate(response.data)
            return image
        except ValidationError as e:
            logger.error(
                f"Error validating generated image model: {e} for data: {response.data}"
            )
            return None

    async def insert(self, images: GeneratedImagesInsert) -> Optional[GeneratedImages]:
        response = (
            self.client.table(self.table_name)
            .insert(images.model_dump(exclude_none=True, mode="json"))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.error("Insert operation returned no data")
            return None

        try:
            return GeneratedImages.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating inserted image model: {e} for data: {response.data}"
            )
            return None

    async def update(
        self, image_id: int, images: GeneratedImagesUpdate
    ) -> Optional[GeneratedImages]:
        response = (
            self.client.table(self.table_name)
            .update(images.model_dump(exclude_none=True, mode="json"))
            .eq("image_id", image_id)
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.warning(f"No image found to update with image_id: {image_id}")
            return None
        try:
            return GeneratedImages.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating updated generated image model: {e} for data: {response.data}"
            )
            return None

    async def delete(self, image_id: int) -> bool:
        """
        Delete an image by image_id. Returns True if successful, False otherwise
        """
        response = (
            self.client.table(self.table_name)
            .delete()
            .eq("image_id", image_id)
            .execute()
        )

        return response.data is not None and len(response.data) > 0
