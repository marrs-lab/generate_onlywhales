"""
Webhook endpoints for external service callbacks.
"""
from fastapi import APIRouter, Request, HTTPException
from logging import getLogger

from app.services.training_service import training_service

logger = getLogger(__name__)
router = APIRouter()


@router.post("/replicate/training")
async def replicate_training_webhook(request: Request):
    """
    Handle Replicate training webhook callbacks.

    Called when training status changes (start, completed, failed).
    """
    try:
        payload = await request.json()
        logger.info(f"Received Replicate training webhook: {payload.get('id')}")

        await training_service.handle_webhook(payload)

        return {"status": "ok"}
    except Exception as e:
        logger.error(f"Error processing training webhook: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Webhook processing failed")
