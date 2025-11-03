from typing import Optional
from uuid import UUID, uuid4
from logging import getLogger
from io import BytesIO

from app.models import (
    ImagesInsert,
    GeneratedImages,
    GeneratedImagesInsert,
    PromptsInsert,
)
from app.db.supabase import (
    SupabaseGeneratedImagesRepository as GeneratedImagesRepo,
    SupabasePromptsRepository as PromptsRepo,
    SupabaseImagesRepository as ImagesRepo,
    SupabaseWhaleSpeciesRepository as WhaleSpeciesRepo,
)
from app.models.enum_types import PublicImageStatusEnum


from app.services.supabase_storage_service import supabase_storage
from app.services.host_model_service import host_model_service

logger = getLogger(__name__)


class GeneratedImagesService:
    def __init__(
        self,
        repository: GeneratedImagesRepo = GeneratedImagesRepo(),
        prompts_repo: PromptsRepo = PromptsRepo(),
        images_repo: ImagesRepo = ImagesRepo(),
        whale_species_repo: WhaleSpeciesRepo = WhaleSpeciesRepo(),
    ):
        self.repository = repository
        self.prompts_repo = prompts_repo
        self.images_repo = images_repo
        self.whale_species_repo = whale_species_repo

    async def generate_and_save_image(
        self,
        prompt_text: str,
        user_id: UUID,
        species_name: Optional[str] = None,
        selected_tags: Optional[list[int]] = None,
        is_freeform: bool = True,
    ) -> Optional[tuple[GeneratedImages, str]]:
        try:
            inference_image = await host_model_service.generate_image(prompt_text)

            if not inference_image:
                logger.error("Image generation failed")
                return None

            image_buffer = BytesIO()
            inference_image.save(image_buffer, format="JPEG", quality=95)
            image_data = image_buffer.getvalue()

            public_url = await supabase_storage.upload_generated_image(
                image_data=image_data, original_filename="generated.jpg"
            )

            if not public_url:
                logger.error("Failed to upload image to storage")
                return None

            species_id = None
            if species_name:
                species = await self.whale_species_repo.get_by_name(species_name)
                species_id = species.id if species else None

            prompt_id = uuid4()
            prompt_data = PromptsInsert(
                id=prompt_id,
                final_prompt=prompt_text,
                freeform_text=prompt_text if is_freeform else None,
                is_freeform=is_freeform,
                selected_tags=selected_tags,
                species_id=species_id,
                user_id=user_id,
            )

            prompt = await self.prompts_repo.insert(prompt_data)
            if not prompt:
                logger.error("Failed to create prompt record")
                return None

            image_id = uuid4()
            image_insert = ImagesInsert(
                id=image_id,
                file_path=public_url,
                image_type="generated",
                user_id=user_id,
                species_id=species_id,
                status=PublicImageStatusEnum.PENDING_CLIP,
            )

            image = await self.images_repo.insert(image_insert)
            if not image:
                logger.error("Failed to create image record")
                return None

            generation_batch_id = uuid4()
            generated_image_data = GeneratedImagesInsert(
                image_id=image_id,
                prompt_id=prompt_id,
                generation_batch_id=generation_batch_id,
                generation_parameters={},  # TODO
            )

            generated_image = await self.repository.insert(generated_image_data)
            if not generated_image:
                logger.error("Failed to create generated_images record")
                return None

            return (generated_image, public_url)

        except Exception as e:
            logger.error(f"Error in generate_and_save_image: {e}")
            return None


generated_images_service = GeneratedImagesService()
