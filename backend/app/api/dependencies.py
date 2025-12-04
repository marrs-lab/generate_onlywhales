from fastapi import Depends, Header, HTTPException, status
from logging import getLogger
from typing import Optional
from uuid import UUID

from pydantic import UUID4
from supabase import Client

from app.core.security import decode_access_token
from app.core.settings import settings
from app.db.session import supabase
from app.db.supabase import SupabaseImagesRepository
from app.services.images_service import ImagesService
from app.services.clip_service import ClipService, get_clip_service_instance

logger = getLogger(__name__)


def get_supabase_client() -> Client:
    return supabase


def get_images_service(
    supabase: Client = Depends(get_supabase_client),
) -> ImagesService:
    repository = SupabaseImagesRepository(supabase)
    return ImagesService(repository)


def get_clip_service() -> ClipService:
    """Get the singleton CLIP service instance.

    The CLIP model is loaded once on first call and reused for all requests.
    """
    return get_clip_service_instance()


# Default system user for development/testing
DEFAULT_USER_ID = UUID("155f77ff-b1f2-40d4-9b7d-d37884f04b8d")


async def get_current_user_id(
    authorization: Optional[str] = Header(None)
) -> UUID4:
    """
    Get the current user ID from JWT token or fallback to default in development.

    In production: Requires valid Supabase JWT token in Authorization header.
    In development: Falls back to default user if no token provided.

    Args:
        authorization: Authorization header with format "Bearer <jwt_token>"

    Returns:
        User UUID

    Raises:
        HTTPException: If authentication fails in production or token is invalid
    """

    # Development mode: Allow unauthenticated access
    if settings.environment == "development" and not authorization:
        logger.debug(
            f"Development mode: Using default user {DEFAULT_USER_ID}"
        )
        return DEFAULT_USER_ID

    # If no auth header provided in production, reject
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization header. Please provide a valid JWT token.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        # Extract token from "Bearer <token>"
        parts = authorization.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authorization header format. Expected: 'Bearer <token>'",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token = parts[1]

        payload = decode_access_token(token)
        if payload and payload.get("sub"):
            try:
                user_id = UUID(payload["sub"])
                logger.debug(f"Authenticated user from local token: {user_id}")
                return user_id
            except ValueError:
                logger.error("Decoded token had invalid UUID: %s", payload["sub"])

        # Fallback: Verify token with Supabase (only in production or if local decode fails)
        # In development, if local token decode fails, return error instead of slow Supabase check
        if settings.environment == "development":
            logger.warning("Development mode: Local token decode failed, rejecting without Supabase verification")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token. Please log in again.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        try:
            user_response = supabase.auth.get_user(token)

            if not user_response or not user_response.user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid or expired token",
                    headers={"WWW-Authenticate": "Bearer"},
                )

            user_id = UUID(user_response.user.id)
            logger.debug(f"Authenticated user from Supabase: {user_id}")
            return user_id

        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token verification failed: {e}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token verification failed",
                headers={"WWW-Authenticate": "Bearer"},
            )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Authentication error: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Authentication service error"
        )
