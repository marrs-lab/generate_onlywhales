"""
API endpoints for LoRA models and training.
Added for LoRA training and model selection feature - 2024-12-01
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from typing import List
from pydantic import UUID4
from logging import getLogger

from app.api.dependencies import get_current_user_id
from app.services.lora_service import lora_service
from app.services.training_service import training_service
from app.services.supabase_storage_service import supabase_storage
from app.api.v1.schemas.lora_schemas import (
    LoraModelResponse,
    LoraModelsListResponse,
    HFValidateRequest,
    HFValidationResponse,
    HFImportRequest,
    TrainingJobResponse,
    TrainingJobsListResponse,
    UploadTrainingImagesResponse,
    StartTrainingRequest,
    StartTrainingResponse,
)

logger = getLogger(__name__)
router = APIRouter(prefix="/lora", tags=["lora"])


# ============================================================================
# LoRA Models Endpoints
# ============================================================================

@router.get("/models", response_model=LoraModelsListResponse)
async def list_models(user_id: UUID4 = Depends(get_current_user_id)):
    """
    List all available LoRA models for the current user.
    Includes public models and user's own models.
    """
    try:
        models = await lora_service.list_available_models(user_id)

        return LoraModelsListResponse(
            models=[
                LoraModelResponse(
                    id=m.id,
                    name=m.name,
                    description=m.description,
                    trigger_word=m.trigger_word,
                    source_type=m.source_type,
                    model_type=m.model_type,
                    weights_url=m.weights_url,
                    external_url=m.external_url,
                    thumbnail_url=m.thumbnail_url,
                    is_owner=m.is_owner,
                    created_at=m.created_at,
                )
                for m in models
            ],
            total=len(models),
        )

    except Exception as e:
        logger.error(f"Error listing LoRA models: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to list models",
        )


@router.get("/models/{model_id}", response_model=LoraModelResponse)
async def get_model(model_id: UUID4, user_id: UUID4 = Depends(get_current_user_id)):
    """Get details of a specific LoRA model."""
    try:
        model = await lora_service.get_model(model_id, user_id)

        if not model:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Model not found or access denied",
            )

        return LoraModelResponse(
            id=model.id,
            name=model.name,
            description=model.description,
            trigger_word=model.trigger_word,
            source_type=model.source_type,
            model_type=model.model_type,
            weights_url=model.weights_url,
            external_url=model.external_url,
            thumbnail_url=model.thumbnail_url,
            is_owner=model.user_id == user_id if model.user_id else False,
            created_at=model.created_at,
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting model {model_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get model",
        )


# ============================================================================
# HuggingFace Import Endpoints
# ============================================================================

@router.post("/models/validate-hf", response_model=HFValidationResponse)
async def validate_huggingface(
    request: HFValidateRequest,
    user_id: UUID4 = Depends(get_current_user_id),
):
    """
    Validate a HuggingFace repository contains a valid LoRA model.
    Checks for compatible weights and detects model type (Flux/SDXL).
    """
    try:
        result = await lora_service.validate_huggingface(request.hf_repo_id)

        return HFValidationResponse(
            is_valid=result.is_valid,
            model_type=result.model_type,
            suggested_name=result.suggested_name,
            suggested_trigger_word=result.suggested_trigger_word,
            weights_file=result.weights_file,
            error_message=result.error_message,
            repo_info=result.repo_info,
        )

    except Exception as e:
        logger.error(f"Error validating HuggingFace repo: {e}")
        return HFValidationResponse(
            is_valid=False,
            error_message=f"Validation failed: {str(e)}",
        )


@router.post("/models/import-hf", response_model=LoraModelResponse)
async def import_huggingface(
    request: HFImportRequest,
    user_id: UUID4 = Depends(get_current_user_id),
):
    """
    Import a LoRA model from HuggingFace.
    Optionally caches weights in storage for reliability.
    """
    try:
        # Validate model_type
        if request.model_type not in ["flux", "sdxl"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="model_type must be 'flux' or 'sdxl'",
            )

        model = await lora_service.import_huggingface_model(
            user_id=user_id,
            hf_repo_id=request.hf_repo_id,
            name=request.model_name,
            trigger_word=request.trigger_word,
            model_type=request.model_type,
            cache_weights=request.cache_weights,
        )

        if not model:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to import model. Please check the repository URL.",
            )

        return LoraModelResponse(
            id=model.id,
            name=model.name,
            description=model.description,
            trigger_word=model.trigger_word,
            source_type=model.source_type,
            model_type=model.model_type,
            weights_url=model.weights_url,
            external_url=model.external_url,
            thumbnail_url=model.thumbnail_url,
            is_owner=True,
            created_at=model.created_at,
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error importing HuggingFace model: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Import failed: {str(e)}",
        )


# ============================================================================
# Training Endpoints
# ============================================================================

@router.post("/training/upload-images", response_model=UploadTrainingImagesResponse)
async def upload_training_images(
    files: List[UploadFile] = File(...),
    user_id: UUID4 = Depends(get_current_user_id),
):
    """
    Upload images for training.
    Returns URLs that can be used with the start-training endpoint.
    """
    try:
        if len(files) < 10 or len(files) > 20:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please upload between 10 and 20 images",
            )

        uploaded_urls = []
        job_id = str(user_id)[:8]  # Temporary job ID for organizing uploads

        for file in files:
            # Validate file type
            if not file.content_type or not file.content_type.startswith("image/"):
                continue

            image_data = await file.read()

            url = await supabase_storage.upload_training_image(
                image_data=image_data,
                user_id=str(user_id),
                job_id=job_id,
                original_filename=file.filename or "image.jpg",
            )

            if url:
                uploaded_urls.append(url)

        if len(uploaded_urls) < 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Only {len(uploaded_urls)} valid images uploaded. Need at least 10.",
            )

        return UploadTrainingImagesResponse(
            urls=uploaded_urls,
            count=len(uploaded_urls),
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error uploading training images: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to upload images",
        )


@router.post("/training/start", response_model=StartTrainingResponse)
async def start_training(
    request: StartTrainingRequest,
    user_id: UUID4 = Depends(get_current_user_id),
):
    """
    Start a new LoRA training job.
    Requires image URLs from the upload-images endpoint.
    """
    try:
        # Validate model_type
        if request.model_type not in ["flux", "sdxl"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="model_type must be 'flux' or 'sdxl'",
            )

        # Validate image count
        if len(request.image_urls) < 10 or len(request.image_urls) > 20:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please provide between 10 and 20 image URLs",
            )

        job = await training_service.create_training_job(
            user_id=user_id,
            model_name=request.model_name,
            trigger_word=request.trigger_word,
            model_type=request.model_type,
            image_urls=request.image_urls,
        )

        if not job:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create training job",
            )

        return StartTrainingResponse(
            job=TrainingJobResponse(
                id=job.id,
                model_name=job.model_name,
                trigger_word=job.trigger_word,
                model_type=job.model_type,
                status=job.status,
                progress=float(job.progress) if job.progress else None,
                error_message=job.error_message,
                estimated_cost=float(job.estimated_cost) if job.estimated_cost else None,
                actual_cost=float(job.actual_cost) if job.actual_cost else None,
                created_at=job.created_at,
                started_at=job.started_at,
                completed_at=job.completed_at,
                output_model_id=job.output_lora_model_id,
            ),
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error starting training: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to start training: {str(e)}",
        )


@router.get("/training/{job_id}", response_model=TrainingJobResponse)
async def get_training_status(
    job_id: UUID4,
    user_id: UUID4 = Depends(get_current_user_id),
):
    """Get the status of a training job."""
    try:
        job = await training_service.get_job(job_id, user_id)

        if not job:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Training job not found",
            )

        return TrainingJobResponse(
            id=job.id,
            model_name=job.model_name,
            trigger_word=job.trigger_word,
            model_type=job.model_type,
            status=job.status,
            progress=float(job.progress) if job.progress else None,
            error_message=job.error_message,
            estimated_cost=float(job.estimated_cost) if job.estimated_cost else None,
            actual_cost=float(job.actual_cost) if job.actual_cost else None,
            created_at=job.created_at,
            started_at=job.started_at,
            completed_at=job.completed_at,
            output_model_id=job.output_lora_model_id,
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting training job {job_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get training job",
        )


@router.get("/training", response_model=TrainingJobsListResponse)
async def list_training_jobs(user_id: UUID4 = Depends(get_current_user_id)):
    """List all training jobs for the current user."""
    try:
        jobs = await training_service.list_user_jobs(user_id)

        return TrainingJobsListResponse(
            jobs=[
                TrainingJobResponse(
                    id=job.id,
                    model_name=job.model_name,
                    trigger_word=job.trigger_word,
                    model_type=job.model_type,
                    status=job.status,
                    progress=float(job.progress) if job.progress else None,
                    error_message=job.error_message,
                    estimated_cost=float(job.estimated_cost) if job.estimated_cost else None,
                    actual_cost=float(job.actual_cost) if job.actual_cost else None,
                    created_at=job.created_at,
                    started_at=job.started_at,
                    completed_at=job.completed_at,
                    output_model_id=job.output_lora_model_id,
                )
                for job in jobs
            ],
            total=len(jobs),
        )

    except Exception as e:
        logger.error(f"Error listing training jobs: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to list training jobs",
        )


@router.post("/training/{job_id}/cancel")
async def cancel_training(
    job_id: UUID4,
    user_id: UUID4 = Depends(get_current_user_id),
):
    """Cancel a pending or running training job."""
    try:
        success = await training_service.cancel_job(job_id, user_id)

        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not cancel training job",
            )

        return {"message": "Training job cancelled"}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error cancelling training job {job_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to cancel training job",
        )
