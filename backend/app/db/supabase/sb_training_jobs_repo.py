"""
Supabase implementation for training jobs repository.
Added for LoRA training and model selection feature - 2024-12-01
"""
from __future__ import annotations
from typing import Optional, List
from pydantic import ValidationError, UUID4
from logging import getLogger

from app.models.training_jobs_model import TrainingJobs, TrainingJobsInsert, TrainingJobsUpdate
from app.db.session import supabase
from app.db.repositories.training_jobs_repo import TrainingJobsRepository

logger = getLogger(__name__)


class SupabaseTrainingJobsRepository(TrainingJobsRepository):
    """Supabase implementation of training jobs repository"""

    def __init__(self, client=supabase):
        self.client = client
        self.table_name = "training_jobs"

    async def get_by_id(self, id: UUID4) -> Optional[TrainingJobs]:
        """Get a training job by ID"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("id", str(id))
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No training job found with id: {id}")
            return None

        try:
            return TrainingJobs.model_validate(response.data)
        except ValidationError as e:
            logger.error(f"Error validating training job: {e} for data: {response.data}")
            return None

    async def get_by_replicate_id(self, replicate_training_id: str) -> Optional[TrainingJobs]:
        """Get a training job by Replicate training ID"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("replicate_training_id", replicate_training_id)
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No training job found with replicate_training_id: {replicate_training_id}")
            return None

        try:
            return TrainingJobs.model_validate(response.data)
        except ValidationError as e:
            logger.error(f"Error validating training job: {e} for data: {response.data}")
            return None

    async def get_by_user(self, user_id: UUID4, limit: int = 50) -> List[TrainingJobs]:
        """Get all training jobs for a user, ordered by created_at desc"""
        try:
            response = (
                self.client.table(self.table_name)
                .select("*")
                .eq("user_id", str(user_id))
                .order("created_at", desc=True)
                .limit(limit)
                .execute()
            )

            if not response.data:
                return []

            jobs = []
            for item in response.data:
                try:
                    job = TrainingJobs.model_validate(item)
                    jobs.append(job)
                except ValidationError as e:
                    logger.error(f"Error validating training job: {e} for data: {item}")

            return jobs
        except Exception as e:
            # Table might not exist - return empty list for demo
            logger.warning(f"Training jobs table may not exist, returning empty list: {e}")
            return []

    async def insert(self, job: TrainingJobsInsert) -> Optional[TrainingJobs]:
        """Insert a new training job"""
        response = (
            self.client.table(self.table_name)
            .insert(job.model_dump(exclude_none=True, mode="json"))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.error("Insert operation returned no data")
            return None

        try:
            return TrainingJobs.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating inserted training job: {e} for data: {response.data}"
            )
            return None

    async def update(self, id: UUID4, job: TrainingJobsUpdate) -> Optional[TrainingJobs]:
        """Update an existing training job"""
        response = (
            self.client.table(self.table_name)
            .update(job.model_dump(exclude_none=True, mode="json"))
            .eq("id", str(id))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.warning(f"No training job found to update with id: {id}")
            return None

        try:
            return TrainingJobs.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating updated training job: {e} for data: {response.data}"
            )
            return None

    async def delete(self, id: UUID4) -> bool:
        """Delete a training job by ID"""
        response = (
            self.client.table(self.table_name)
            .delete()
            .eq("id", str(id))
            .execute()
        )

        return response.data is not None and len(response.data) > 0
