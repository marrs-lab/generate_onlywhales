from fastapi import APIRouter, Depends, HTTPException
from app.api.dependencies import get_images_service
from typing import List
from app.services.images_service import ImagesService
from app.api.v1.schemas.images_schemas import (
    ImageForDisplayResponse,
    ImagesListForModelOverviewResponse,
)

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
