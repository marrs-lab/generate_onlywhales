"""
Training service for managing LoRA training jobs.
Added for LoRA training and model selection feature - 2024-12-01
"""
from __future__ import annotations
from typing import Optional, List
from uuid import UUID, uuid4
from logging import getLogger
from datetime import datetime
from decimal import Decimal
import io
import zipfile
import replicate

import requests as http_requests

from app.models import TrainingJobs, TrainingJobsInsert, TrainingJobsUpdate, TrainingJobStatus
from app.db.supabase import SupabaseTrainingJobsRepository
from app.services.supabase_storage_service import supabase_storage
from app.services.lora_service import lora_service
from app.core.settings import settings

logger = getLogger(__name__)


class TrainingService:
    """Service for managing LoRA training jobs via Replicate"""

    def __init__(
        self,
        repository: SupabaseTrainingJobsRepository = SupabaseTrainingJobsRepository(),
    ):
        self.repository = repository
        self._client: Optional[replicate.Client] = None
        if settings.replicate_api_token:
            self._client = replicate.Client(api_token=settings.replicate_api_token)

    async def create_training_job(
        self,
        user_id: UUID,
        model_name: str,
        trigger_word: str,
        model_type: str,
        image_urls: List[str],
    ) -> Optional[TrainingJobs]:
        """
        Create and start a new LoRA training job.

        Args:
            user_id: User creating the training job
            model_name: Name for the trained model
            trigger_word: Trigger word for the LoRA
            model_type: 'flux' or 'sdxl'
            image_urls: List of URLs to training images

        Returns:
            Created TrainingJobs record or None if failed
        """
        if not self._client:
            logger.error("Replicate client not initialized")
            return None

        try:
            job_id = uuid4()

            # Determine trainer model and cost estimate
            if model_type == "flux":
                trainer_model = settings.flux_trainer_model
                estimated_cost = Decimal(str(settings.flux_training_cost_estimate))
            else:
                trainer_model = settings.sdxl_trainer_model
                estimated_cost = Decimal(str(settings.sdxl_training_cost_estimate))

            # Create ZIP file from image URLs
            zip_url = await self._create_training_zip(user_id, job_id, image_urls)
            if not zip_url:
                logger.error("Failed to create training images ZIP")
                return None

            # Create training job record
            job_insert = TrainingJobsInsert(
                id=job_id,
                user_id=user_id,
                model_name=model_name,
                trigger_word=trigger_word,
                model_type=model_type,
                trainer_model=trainer_model,
                status=TrainingJobStatus.PENDING.value,
                input_images_url=zip_url,
                estimated_cost=estimated_cost,
            )

            job = await self.repository.insert(job_insert)
            if not job:
                logger.error("Failed to create training job record")
                return None

            # Start training on Replicate
            await self._start_replicate_training(job)

            return job

        except Exception as e:
            logger.error(f"Error creating training job: {e}", exc_info=True)
            return None

    async def _create_training_zip(
        self, user_id: UUID, job_id: UUID, image_urls: List[str]
    ) -> Optional[str]:
        """Download images and create a ZIP file for training"""
        import requests

        try:
            zip_buffer = io.BytesIO()

            with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
                for i, url in enumerate(image_urls):
                    try:
                        response = requests.get(url, timeout=30)
                        response.raise_for_status()

                        # Determine extension from URL or content type
                        ext = ".jpg"
                        content_type = response.headers.get("content-type", "")
                        if "png" in content_type:
                            ext = ".png"
                        elif "webp" in content_type:
                            ext = ".webp"

                        filename = f"image_{i:03d}{ext}"
                        zf.writestr(filename, response.content)
                        logger.info(f"Added {filename} to training ZIP")

                    except Exception as img_err:
                        logger.warning(f"Failed to download image {url}: {img_err}")
                        continue

            zip_buffer.seek(0)
            zip_data = zip_buffer.getvalue()

            # Upload to Supabase storage
            zip_url = await supabase_storage.upload_training_images_zip(
                zip_data=zip_data,
                user_id=str(user_id),
                job_id=str(job_id),
            )

            return zip_url

        except Exception as e:
            logger.error(f"Error creating training ZIP: {e}", exc_info=True)
            return None

    def _create_destination_model(self, model_name: str) -> bool:
        """Create destination model on Replicate if it doesn't exist"""
        try:
            sanitized_name = model_name.lower().replace(' ', '-').replace('_', '-')
            response = http_requests.post(
                'https://api.replicate.com/v1/models',
                headers={
                    'Authorization': f'Bearer {settings.replicate_api_token}',
                    'Content-Type': 'application/json'
                },
                json={
                    'owner': settings.replicate_username,
                    'name': sanitized_name,
                    'visibility': 'public',
                    'hardware': 'gpu-l40s'
                },
                timeout=30
            )
            # 201 = created, 409 = conflict (already exists), 422 = validation error (already exists)
            if response.status_code in [201, 409, 422]:
                logger.info(f"Destination model created/exists: {settings.replicate_username}/{sanitized_name}")
                return True
            else:
                logger.error(f"Failed to create destination model: {response.status_code} - {response.text}")
                return False
        except Exception as e:
            logger.error(f"Error creating destination model: {e}")
            return False

    async def _start_replicate_training(self, job: TrainingJobs) -> None:
        """Start training on Replicate"""
        if not self._client:
            return

        try:
            # Construct webhook URL
            base = settings.replicate_webhook_base_url.rstrip("/")
            webhook_url = f"{base}/api/v1/webhooks/replicate/training"
            # Construct destination model name
            sanitized_name = job.model_name.lower().replace(' ', '-').replace('_', '-')
            destination = f"{settings.replicate_username}/{sanitized_name}"

            # Create destination model on Replicate first
            if not self._create_destination_model(job.model_name):
                await self.repository.update(
                    job.id,
                    TrainingJobsUpdate(
                        status=TrainingJobStatus.FAILED.value,
                        error_message="Failed to create destination model on Replicate",
                    )
                )
                return

            logger.info(f"Starting Replicate training for job {job.id}")
            logger.info(f"Trainer: {job.trainer_model}")
            logger.info(f"Destination: {destination}")
            logger.info(f"Webhook: {webhook_url}")

            if job.model_type == "flux":
                # Flux trainer input
                training_input = {
                    "input_images": job.input_images_url,
                    "trigger_word": job.trigger_word,
                    "steps": 1000,
                    "lora_rank": 16,
                    "autocaption": True,
                }
            else:
                # SDXL trainer input (stability-ai/sdxl)
                training_input = {
                    "input_images": job.input_images_url,
                    "token_string": job.trigger_word,
                    "caption_prefix": f"a photo of {job.trigger_word}",
                    "is_lora": True,
                    "max_train_steps": 1000,
                    "resolution": 1024,
                }

            # Create training
            training = self._client.trainings.create(
                version=job.trainer_model,
                input=training_input,
                destination=destination,
                webhook=webhook_url,
                webhook_events_filter=["start", "completed"],
            )

            # Update job with Replicate training ID
            await self.repository.update(
                job.id,
                TrainingJobsUpdate(
                    replicate_training_id=training.id,
                    status=TrainingJobStatus.QUEUED.value,
                )
            )

            logger.info(f"Training started with Replicate ID: {training.id}")

        except replicate.exceptions.ReplicateError as exc:
            error_msg = f"Replicate error: {exc.detail or exc.title or str(exc)}"
            logger.error(f"Replicate training error for job {job.id}: {error_msg}")
            await self.repository.update(
                job.id,
                TrainingJobsUpdate(
                    status=TrainingJobStatus.FAILED.value,
                    error_message=error_msg,
                )
            )
        except Exception as e:
            error_msg = f"Training error: {str(e)}"
            logger.error(f"Error starting Replicate training for job {job.id}: {e}", exc_info=True)
            await self.repository.update(
                job.id,
                TrainingJobsUpdate(
                    status=TrainingJobStatus.FAILED.value,
                    error_message=error_msg,
                )
            )

    async def handle_webhook(self, payload: dict) -> None:
        """
        Handle Replicate training webhook.

        Called when training status changes (start, completed).
        """
        try:
            training_id = payload.get("id")
            status = payload.get("status")
            output = payload.get("output", {})

            logger.info(f"Received training webhook: {training_id}, status: {status}")

            # Find the training job
            job = await self.repository.get_by_replicate_id(training_id)
            if not job:
                logger.warning(f"No training job found for Replicate ID: {training_id}")
                return

            if status == "starting":
                await self.repository.update(
                    job.id,
                    TrainingJobsUpdate(
                        status=TrainingJobStatus.PROCESSING.value,
                        started_at=datetime.utcnow(),
                    )
                )

            elif status == "succeeded":
                # Extract output weights URL and version
                weights_url = output.get("weights")
                version = output.get("version")

                # Create the LoRA model record
                lora_model = await lora_service.create_from_training(
                    user_id=job.user_id,
                    name=job.model_name,
                    trigger_word=job.trigger_word,
                    model_type=job.model_type,
                    weights_url=weights_url,
                    replicate_model_version=version,
                    training_job_id=job.id,
                )

                await self.repository.update(
                    job.id,
                    TrainingJobsUpdate(
                        status=TrainingJobStatus.SUCCEEDED.value,
                        completed_at=datetime.utcnow(),
                        output_weights_url=weights_url,
                        output_lora_model_id=lora_model.id if lora_model else None,
                    )
                )

                logger.info(f"Training completed successfully for job {job.id}")

            elif status == "failed":
                error = payload.get("error", "Unknown error")
                await self.repository.update(
                    job.id,
                    TrainingJobsUpdate(
                        status=TrainingJobStatus.FAILED.value,
                        completed_at=datetime.utcnow(),
                        error_message=str(error),
                    )
                )

                logger.error(f"Training failed for job {job.id}: {error}")

            elif status == "canceled":
                await self.repository.update(
                    job.id,
                    TrainingJobsUpdate(
                        status=TrainingJobStatus.CANCELLED.value,
                        completed_at=datetime.utcnow(),
                    )
                )

        except Exception as e:
            logger.error(f"Error handling training webhook: {e}", exc_info=True)

    async def get_job(self, job_id: UUID, user_id: UUID) -> Optional[TrainingJobs]:
        """Get a training job by ID (validates user ownership)"""
        job = await self.repository.get_by_id(job_id)

        if not job or job.user_id != user_id:
            return None

        return job

    async def list_user_jobs(self, user_id: UUID, limit: int = 50) -> List[TrainingJobs]:
        """List all training jobs for a user"""
        return await self.repository.get_by_user(user_id, limit)

    async def cancel_job(self, job_id: UUID, user_id: UUID) -> bool:
        """Cancel a pending or running training job"""
        job = await self.get_job(job_id, user_id)

        if not job:
            return False

        # Can only cancel pending or processing jobs
        if job.status not in [TrainingJobStatus.PENDING.value, TrainingJobStatus.QUEUED.value, TrainingJobStatus.PROCESSING.value]:
            return False

        # Cancel on Replicate if training has started
        if job.replicate_training_id and self._client:
            try:
                self._client.trainings.cancel(job.replicate_training_id)
            except Exception as e:
                logger.warning(f"Could not cancel Replicate training: {e}")

        # Update status
        await self.repository.update(
            job_id,
            TrainingJobsUpdate(
                status=TrainingJobStatus.CANCELLED.value,
                completed_at=datetime.utcnow(),
            )
        )

        return True


# Singleton instance
training_service = TrainingService()
