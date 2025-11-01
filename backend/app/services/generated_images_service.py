from typing import List, Optional
from uuid import UUID

from app.models import (
    Images,
    ImagesInsert,
    GeneratedImages,
    GeneratedImagesInsert,
    Prompts,
    PromptsInsert,
)
from app.db.supabase import (
    SupabaseGeneratedImagesRepository as GeneratedImagesRepo,
    SupabasePromptsRepository as PromptsRepo,
)

from app.services.supabase_storage_service import supabase_storage


class GeneratedImagesService:
    def __init__(
        self,
        repository: GeneratedImagesRepo = GeneratedImagesRepo(),
        prompts_repo: PromptsRepo = PromptsRepo(),
    ):
        self.repository = repository
        self.prompts_repo = prompts_repo

    async def generate_image_with_prompt(
        self,
        prompt_text: str,
        image_url: str,
        metadata: Optional[dict] = None,
    ) -> Optional[GeneratedImages]:
        """Generate and save a generated image along with its prompt"""

    async def create_and_save_generated_image(
        self,
        image_data: GeneratedImagesInsert,
        prompt_data: PromptsInsert,
    ) -> Optional[GeneratedImages]:
        """Create and save a generated image along with its prompt"""
        prompt = await self.prompts_repo.insert(prompt_data)
        if not prompt:
            return None

        image_data.prompt_id = prompt.id
        generated_image = await self.repository.insert(image_data)
        return generated_image
