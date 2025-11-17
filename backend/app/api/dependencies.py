from fastapi import Depends
from supabase import Client
from pydantic import UUID4
from app.db.session import supabase
from app.db.supabase import SupabaseImagesRepository
from app.services.images_service import ImagesService
from uuid import UUID


def get_supabase_client() -> Client:
    return supabase


def get_images_service(
    supabase: Client = Depends(get_supabase_client),
) -> ImagesService:
    repository = SupabaseImagesRepository(supabase)
    return ImagesService(repository)


# Default system user for development/testing needs replaced
DEFAULT_USER_ID = UUID("d49e599f-9522-4283-bba4-54accd757264")


async def get_current_user_id() -> UUID4:
    # TODO: Replace with actual authentication when ready.
    return DEFAULT_USER_ID
