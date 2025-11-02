from fastapi import APIRouter, Depends, HTTPException, status
from app.api.dependencies import get_images_service
from typing import List
from pydantic import UUID4
from logging import getLogger

from app.services.images_service import ImagesService
from app.services.generated_images_service import generated_images_service
from app.api.v1.schemas.images_schemas import (
    ImageForDisplayResponse,
    ImagesListForModelOverviewResponse,
    GenerateImageRequest,
    GenerateImageResponse,
)

logger = getLogger(__name__)
router = APIRouter(prefix="/images")


@router.get("/species", response_model=ImagesListForModelOverviewResponse)
async def get_images_by_species(
    species_name: str,
    amount: int = 4,
    images_service: ImagesService = Depends(get_images_service),
):
    try:

        images_model = await images_service.get_images_for_species_name(
            species_name, amount
        )
        images: List[ImageForDisplayResponse] = []
        for img in images_model:
            images.append(
                ImageForDisplayResponse(
                    id=img.id,
                    url=img.file_path,
                    description=None,  # maybe handling to create desc?
                    created_at=img.created_at,
                )
            )
        return ImagesListForModelOverviewResponse(images=images, total=len(images))
    except Exception as e:
        raise HTTPException(
            status_code=404, detail=f"No images found for species: {species_name}"
        )


@router.post("/generate", response_model=GenerateImageResponse)
async def generate_image(
    request: GenerateImageRequest,
):
    try:
        # TODO: Get actual user_id from authentication
        # For now, using a placeholder UUID
        from uuid import UUID

        user_id: UUID4 = UUID("b82380c0-f91e-46be-bf6c-c4948a2c7987", version=4)

        logger.info(f"Generating image with prompt: {request.prompt}")

        result = await generated_images_service.generate_and_save_image(
            prompt_text=request.prompt,
            user_id=user_id,
            species_name=request.species_name,
            selected_tags=request.selected_tags,
            is_freeform=request.is_freeform,
        )

        if not result:
            logger.error("Image generation failed")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate image",
            )

        generated_image, public_url = result

        logger.info(f"Successfully generated image: {generated_image.image_id}")

        return GenerateImageResponse(
            success=True,
            image_url=public_url,
            image_id=generated_image.image_id,
            prompt_id=generated_image.prompt_id,
            message="Image generated successfully",
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in generate_image endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during image generation: {str(e)}",
        )
