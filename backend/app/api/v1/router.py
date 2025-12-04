from fastapi import APIRouter

from app.api.v1.endpoints import auth, contact, images, uploads, clip, lora, webhooks

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(contact.router)
api_router.include_router(images.router, tags=["images"])
api_router.include_router(uploads.router)
api_router.include_router(clip.router, tags=["clip"])
api_router.include_router(lora.router, tags=["lora"])
api_router.include_router(webhooks.router, prefix="/webhooks", tags=["webhooks"])
