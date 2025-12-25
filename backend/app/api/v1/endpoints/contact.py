from logging import getLogger
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, constr

from app.services.contact_service import contact_service

logger = getLogger(__name__)
router = APIRouter(prefix="/contact", tags=["contact"])


class ContactRequest(BaseModel):
    name: constr(strip_whitespace=True, min_length=1)
    email: EmailStr
    subject: constr(strip_whitespace=True, min_length=1)
    message: constr(strip_whitespace=True, min_length=1, max_length=5000)


class ContactResponse(BaseModel):
    id: str
    created_at: str


@router.post("", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
async def submit_contact(request: ContactRequest) -> ContactResponse:
    try:
        stored = await contact_service.submit_message(
            name=request.name,
            email=request.email,
            subject=request.subject,
            message=request.message,
        )
        return ContactResponse(id=str(stored.id), created_at=stored.created_at.isoformat())
    except Exception as exc:
        logger.error("Contact form submission failed: %s", exc, exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to submit contact form",
        ) from exc
