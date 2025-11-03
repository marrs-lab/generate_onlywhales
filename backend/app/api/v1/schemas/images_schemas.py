from pydantic import BaseModel
from typing import List
from datetime import datetime
from uuid import UUID


class ImageForDisplayResponse(BaseModel):
    id: UUID
    url: str
    description: str | None = None
    created_at: datetime


class ImagesListForModelOverviewResponse(BaseModel):
    images: List[ImageForDisplayResponse]
    total: int
