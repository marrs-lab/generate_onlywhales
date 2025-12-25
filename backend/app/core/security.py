from datetime import datetime, timedelta, UTC
import secrets
from typing import Any, Dict

from jose import JWTError, jwt

from app.core.settings import settings


def create_access_token(
    data: Dict[str, Any], expires_delta: timedelta | None = None
) -> str:
    to_encode = data.copy()
    expire = datetime.now(UTC) + (
        expires_delta or timedelta(minutes=settings.access_token_expire_minutes)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(
        to_encode, settings.auth_secret_key, algorithm=settings.auth_algorithm
    )


def decode_access_token(token: str) -> Dict[str, Any] | None:
    try:
        return jwt.decode(
            token, settings.auth_secret_key, algorithms=[settings.auth_algorithm]
        )
    except JWTError:
        return None


def verify_demo_credentials(email: str, password: str) -> bool:
    return secrets.compare_digest(
        email.strip().lower(), settings.demo_login_email.strip().lower()
    ) and secrets.compare_digest(password, settings.demo_login_password)
