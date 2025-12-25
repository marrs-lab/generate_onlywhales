from fastapi import APIRouter, Depends, HTTPException, status
from logging import getLogger
from pydantic import UUID4

from app.services.clip_service import ClipService
from app.api.dependencies import get_clip_service
from app.api.v1.schemas.clip_schemas import (
    ClipEvaluateRequest,
    ClipEvaluateResponse,
)

logger = getLogger(__name__)
router = APIRouter(prefix="/clip")


@router.post("/evaluate", response_model=ClipEvaluateResponse)
async def evaluate_image(
    request: ClipEvaluateRequest,
    clip_service: ClipService = Depends(get_clip_service),
):
    """Evaluate an image using CLIP to determine if it contains whale content.

    This endpoint:
    1. Downloads the image from the provided URL
    2. Computes CLIP embeddings
    3. Compares against whale species centroid
    4. Updates the image status in the database

    Args:
        request: Contains image_id and image_url

    Returns:
        ClipEvaluateResponse with score, pass/fail status, and updated image status
    """
    try:
        logger.info(f"Evaluating image {request.image_id} from {request.image_url}")

        # Evaluate and update the image
        clip_score, new_status = await clip_service.evaluate_and_update_image(
            image_id=request.image_id,
            image_url=request.image_url,
        )

        passes_threshold = clip_score >= clip_service.threshold

        logger.info(
            f"Image {request.image_id} evaluated: "
            f"score={clip_score:.4f}, status={new_status}"
        )

        return ClipEvaluateResponse(
            success=True,
            image_id=request.image_id,
            clip_score=clip_score,
            passes_threshold=passes_threshold,
            threshold=clip_service.threshold,
            status=new_status.value,
            message=f"Image {'passed' if passes_threshold else 'failed'} CLIP evaluation",
        )

    except ValueError as e:
        logger.error(f"Validation error in evaluate_image: {e}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Error in evaluate_image endpoint: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to evaluate image: {str(e)}",
        )
