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
from app.services.host_model_service import host_model_service, ModelInferenceError
from app.services.lora_service import lora_service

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
        lora_model_id: Optional[UUID] = None,
    ) -> Optional[tuple[GeneratedImages, str]]:
        """
        Generate an AI image and save it to the database with full metadata.

        Args:
            prompt_text: Text prompt for image generation
            user_id: UUID of the user generating the image
            species_name: Optional whale species name
            selected_tags: Optional list of tag IDs for structured prompts
            is_freeform: Whether this is a freeform prompt (True) or tag-based (False)

        Returns:
            Tuple of (GeneratedImages record, public_url) or None if failed
        """
        try:
            # Generate image (with LoRA if specified)
            if lora_model_id:
                # Look up the LoRA model to get weights URL and type
                lora_model = await lora_service.get_model_for_inference(lora_model_id)
                if not lora_model:
                    logger.warning(f"LoRA model {lora_model_id} not found, using default")
                    result = await host_model_service.generate_image(prompt_text)
                else:
                    # Use weights_url if available, otherwise fall back to external_url
                    lora_url = lora_model.weights_url or lora_model.external_url
                    if not lora_url:
                        logger.warning(f"LoRA model {lora_model_id} has no weights URL, using default")
                        result = await host_model_service.generate_image(prompt_text)
                    else:
                        result = await host_model_service.generate_image_with_lora(
                            prompt=prompt_text,
                            lora_weights_url=lora_url,
                            model_type=lora_model.model_type,
                            lora_scale=0.8,
                        )
            else:
                result = await host_model_service.generate_image(prompt_text)

            if not result:
                logger.error("Image inference failed")
                return None

            # Unpack image and generation parameters
            inference_image, generation_params = result
            logger.info(f"Image generated with parameters: {generation_params}")

            # Convert to JPEG
            image_buffer = BytesIO()
            inference_image.save(image_buffer, format="JPEG", quality=95)
            image_data = image_buffer.getvalue()

            # Upload to storage
            public_url = await supabase_storage.upload_generated_image(
                image_data=image_data, original_filename="generated.jpg"
            )

            if not public_url:
                logger.error("Failed to upload image to storage")
                return None

            # Resolve species name to ID
            species_id = None
            if species_name:
                species = await self.whale_species_repo.get_by_name(species_name)
                species_id = species.id if species else None
                if species:
                    logger.info(f"Resolved species '{species_name}' to ID: {species_id}")

            # Create prompt record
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

            # Create image record (status: PENDING_CLIP for quality scoring)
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

            # Create generated_images record with full parameters
            generation_batch_id = uuid4()
            generated_image_data = GeneratedImagesInsert(
                image_id=image_id,
                prompt_id=prompt_id,
                generation_batch_id=generation_batch_id,
                generation_parameters=generation_params,  # Now includes all params!
                guidance_scale=generation_params.get("guidance_scale"),
                inference_steps=generation_params.get("num_inference_steps"),
                seed=generation_params.get("seed"),
                lora_model_id=lora_model_id,
            )

            generated_image = await self.repository.insert(generated_image_data)
            if not generated_image:
                logger.error("Failed to create generated_images record")
                return None

            logger.info(
                f"Successfully generated and saved image: {image_id}, "
                f"prompt: {prompt_id}, batch: {generation_batch_id}"
            )

            return (generated_image, public_url)

        except ModelInferenceError as exc:
            logger.error("Upstream model provider failed: %s", exc)
            raise
        except Exception as e:
            logger.error(f"Error in generate_and_save_image: {e}", exc_info=True)
            return None


generated_images_service = GeneratedImagesService()
