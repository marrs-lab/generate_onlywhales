from __future__ import annotations
from typing import Optional, List
from pydantic import ValidationError, UUID4
from logging import getLogger

from app.db.session import supabase
from app.models.prompts_model import (
    Prompts,
    PromptsInsert,
    PromptsUpdate,
)
from app.db.repositories.prompts_repo import PromptsRepository

logger = getLogger(__name__)


class SupabasePromptsRepository(PromptsRepository):
    def __init__(self, client=supabase):
        self.client = client
        self.table_name = "prompts"

    async def get_by_id(self, id: UUID4) -> Optional[Prompts]:
        response = (
            self.client.table(self.table_name)
            .select("*")
            .eq("id", id)
            .single()
            .execute()
        )

        if not response.data:
            logger.info(f"No prompt found with id: {id}")
            return None

        try:
            prompt = Prompts.model_validate(response.data)
            return prompt
        except ValidationError as e:
            logger.error(
                f"Error validating prompt model: {e} for data: {response.data}"
            )
            return None

    async def insert(self, prompts: PromptsInsert) -> Optional[Prompts]:
        response = (
            self.client.table(self.table_name)
            .insert(prompts.model_dump(exclude_none=True, mode="json"))
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.error("Insert operation returned no data")
            return None

        try:
            return Prompts.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating inserted image model: {e} for data: {response.data}"
            )
            return None

    async def update(self, id: UUID4, prompts: PromptsUpdate) -> Optional[Prompts]:
        response = (
            self.client.table(self.table_name)
            .update(prompts.model_dump(exclude_none=True, mode="json"))
            .eq("id", id)
            .execute()
        )

        if not response.data or len(response.data) == 0:
            logger.warning(f"No prompt found to update with id: {id}")
            return None
        try:
            return Prompts.model_validate(response.data[0])
        except ValidationError as e:
            logger.error(
                f"Error validating updated prompt model: {e} for data: {response.data}"
            )
            return None

    async def delete(self, id: UUID4) -> bool:
        """
        Delete a prompt by id. Returns True if successful, False otherwise
        """
        response = self.client.table(self.table_name).delete().eq("id", id).execute()

        return response.data is not None and len(response.data) > 0
