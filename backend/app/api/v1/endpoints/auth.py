from datetime import timedelta
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr

from app.api.dependencies import DEFAULT_USER_ID
from app.core.security import create_access_token, verify_demo_credentials
from app.core.settings import settings

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: UUID
    email: EmailStr


@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest) -> LoginResponse:
    if not verify_demo_credentials(request.email, request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    expires = timedelta(minutes=settings.access_token_expire_minutes)
    token = create_access_token({"sub": str(DEFAULT_USER_ID), "email": request.email}, expires)
    return LoginResponse(access_token=token, user_id=DEFAULT_USER_ID, email=request.email)
