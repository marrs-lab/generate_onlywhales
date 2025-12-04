from fastapi import APIRouter, Depends, HTTPException, status
from app.api.dependencies import get_images_service, get_current_user_id
from typing import List
from pydantic import UUID4, ValidationError
from logging import getLogger

from app.services.images_service import ImagesService
from app.services.generated_images_service import generated_images_service
from app.services.host_model_service import ModelInferenceError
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
    """
    Get approved images for a specific whale species.

    Args:
        species_name: Common name of the whale species (e.g., "Humpback Whale")
        amount: Maximum number of images to return (default: 4)

    Returns:
        List of approved images with metadata

    Raises:
        404: If species not found or no images available
        422: If validation fails
        500: If server error occurs
    """
    try:
        images_model = await images_service.get_images_for_species_name(
            species_name, amount
        )
    except Exception as e:
        logger.error(f"Error fetching images for species '{species_name}': {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Species '{species_name}' not found or no images available",
        )

    images: List[ImageForDisplayResponse] = []
    if images_model:
        for img in images_model:
            images.append(
                ImageForDisplayResponse(
                    id=img.id,
                    url=img.file_path,
                    description=None,  # TODO: Add image descriptions
                    created_at=img.created_at,
                )
            )

    return ImagesListForModelOverviewResponse(images=images, total=len(images))


@router.post("/generate", response_model=GenerateImageResponse)
async def generate_image(
    request: GenerateImageRequest,
    user_id: UUID4 = Depends(get_current_user_id),
):
    try:
        logger.info(f"User {user_id} generating image with prompt: {request.prompt}")
        if not request.prompt:
            prompt = "A majestic whale"
        else:
            prompt = request.prompt

        result = await generated_images_service.generate_and_save_image(
            prompt_text=prompt,
            user_id=user_id,
            species_name=request.species_name,
            selected_tags=request.selected_tags,
            is_freeform=request.is_freeform,
            lora_model_id=request.lora_model_id,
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

    except ModelInferenceError as exc:
        raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in generate_image endpoint: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred during image generation: {str(e)}",
        )
