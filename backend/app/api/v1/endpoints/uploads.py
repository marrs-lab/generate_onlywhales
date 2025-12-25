from typing import Optional

from fastapi import APIRouter, Depends, File, Form, UploadFile
from pydantic import BaseModel, constr
from uuid import UUID

from app.api.dependencies import get_current_user_id
from app.services.upload_service import upload_service

router = APIRouter(prefix="/uploads", tags=["uploads"])


class UploadResponse(BaseModel):
    image_id: UUID
    public_url: str


@router.post("", response_model=UploadResponse)
async def upload_image(
    consent: constr(strip_whitespace=True, min_length=2) = Form(...),
    notes: Optional[str] = Form(None),
    species_id: Optional[int] = Form(None),
    species_name: Optional[str] = Form(None),
    file: UploadFile = File(...),
    user_id: UUID = Depends(get_current_user_id),
) -> UploadResponse:
    payload = await upload_service.handle_upload(
        user_id=user_id,
        filename=file.filename or "upload.jpg",
        file_bytes=await file.read(),
        content_type=file.content_type or "image/jpeg",
        consent=consent,
        notes=notes,
        species_id=species_id,
        species_name=species_name,
    )
    return UploadResponse(image_id=UUID(payload["image_id"]), public_url=payload["public_url"])
