from fastapi import Depends
from supabase import Client
from app.db.session import supabase
from app.db.supabase import SupabaseImagesRepository
from app.services.images_service import ImagesService


def get_supabase_client() -> Client:
    return supabase


def get_images_service(
    supabase: Client = Depends(get_supabase_client),
) -> ImagesService:
    repository = SupabaseImagesRepository(supabase)
    return ImagesService(repository)
