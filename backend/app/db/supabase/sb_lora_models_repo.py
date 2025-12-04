"""
Supabase implementation for LoRA models repository.
Added for LoRA training and model selection feature - 2024-12-01
"""
from __future__ import annotations
from typing import Optional, List
from pydantic import ValidationError, UUID4
from logging import getLogger

from app.models.lora_models_model import LoraModels, LoraModelsInsert, LoraModelsUpdate
from app.db.session import supabase
from app.db.repositories.lora_models_repo import LoraModelsRepository

logger = getLogger(__name__)


class SupabaseLoraModelsRepository(LoraModelsRepository):
    """Supabase implementation of LoRA models repository"""

    def __init__(self, client=supabase):
        self.client = client
        self.table_name = "lora_models"

    async def get_by_id(self, id: UUID4) -> Optional[LoraModels]:
        """Get a LoRA model by ID"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("id", str(id))
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No LoRA model found with id: {id}")
            return None

        try:
            return LoraModels.model_validate(response.data)
        except ValidationError as e:
            logger.error(f"Error validating LoRA model: {e} for data: {response.data}")
            return None

    async def get_all_public_active(self) -> List[LoraModels]:
        """Get all public and active LoRA models"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("is_public", True)
            .eq("is_active", True)
            .order("created_at", desc=True)
            .execute()
        )

        if not response.data:
            return []

        models = []
        for item in response.data:
            try:
                model = LoraModels.model_validate(item)
                models.append(model)
            except ValidationError as e:
                logger.error(f"Error validating LoRA model: {e} for data: {item}")

        return models

    async def get_by_user(self, user_id: UUID4) -> List[LoraModels]:
        """Get all LoRA models owned by a user"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("user_id", str(user_id))
            .order("created_at", desc=True)
            .execute()
        )

        if not response.data:
            return []

        models = []
        for item in response.data:
            try:
                model = LoraModels.model_validate(item)
                models.append(model)
            except ValidationError as e:
                logger.error(f"Error validating LoRA model: {e} for data: {item}")

        return models

    async def get_available_for_user(self, user_id: UUID4) -> List[LoraModels]:
        """
        Get all models available to a user:
        - All public active models
        - User's own models (even if not public)
        """
        try:
            # Get public active models
            public_response = (
                self.client.table(self.table_name)
                .select("*")
                .eq("is_public", True)
                .eq("is_active", True)
                .execute()
            )

            # Get user's own models
            user_response = (
                self.client.table(self.table_name)
                .select("*")
                .eq("user_id", str(user_id))
                .eq("is_active", True)
                .execute()
            )

            # Combine and deduplicate by ID
            seen_ids = set()
            models = []

            all_data = (public_response.data or []) + (user_response.data or [])

            for item in all_data:
                item_id = item.get("id")
                if item_id in seen_ids:
                    continue
                seen_ids.add(item_id)

                try:
                    model = LoraModels.model_validate(item)
                    models.append(model)
                except ValidationError as e:
                    logger.error(f"Error validating LoRA model: {e} for data: {item}")

            # Sort by created_at desc
            models.sort(key=lambda m: m.created_at, reverse=True)

            return models
        except Exception as e:
            # Table might not exist - return empty list for demo
            logger.warning(f"LoRA models table may not exist, returning empty list: {e}")
            return []

    async def insert(self, model: LoraModelsInsert) -> Optional[LoraModels]:
        """Insert a new LoRA model"""
        response = (
            self.client.table(self.table_name)
            .insert(model.model_dump(exclude_none=True, mode="json"))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.error("Insert operation returned no data")
            return None

        try:
            return LoraModels.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating inserted LoRA model: {e} for data: {response.data}"
            )
            return None

    async def update(self, id: UUID4, model: LoraModelsUpdate) -> Optional[LoraModels]:
        """Update an existing LoRA model"""
        response = (
            self.client.table(self.table_name)
            .update(model.model_dump(exclude_none=True, mode="json"))
            .eq("id", str(id))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.warning(f"No LoRA model found to update with id: {id}")
            return None

        try:
            return LoraModels.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating updated LoRA model: {e} for data: {response.data}"
            )
            return None

    async def delete(self, id: UUID4) -> bool:
        """Delete a LoRA model by ID"""
        response = (
            self.client.table(self.table_name)
            .delete()
            .eq("id", str(id))
            .execute()
        )

        return response.data is not None and len(response.data) > 0

    async def get_system_default(self) -> Optional[LoraModels]:
        """Get the system default LoRA model"""
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("source_type", "system_default")
            .eq("is_active", True)
            .limit(1)
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.info("No system default LoRA model found")
            return None

        try:
            return LoraModels.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(f"Error validating system default LoRA model: {e}")
            return None
