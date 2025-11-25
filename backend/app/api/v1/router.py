from fastapi import APIRouter
from app.api.v1.endpoints import images, clip

api_router = APIRouter()
api_router.include_router(images.router, tags=["images"])
api_router.include_router(clip.router, tags=["clip"])
