from logging import getLogger
import uuid
from pathlib import Path
from typing import Optional
from supabase import Client, create_client
from pydantic import UUID4

from app.core.settings import settings
from app.db.session import supabase

logger = getLogger(__name__)


class SupabaseStorageService:

    def __init__(self):
        self.client: Client = supabase
        self.bucket_name = "Images"

    def _get_file_path(self, folder: str, filename: str) -> str:
        ext = Path(filename).suffix or ".jpg"
        unique_name = f"{uuid.uuid4()}{ext}"
        return f"{folder}/{unique_name}"

    def _convert_url_for_client(self, url: str) -> str:
        """Convert internal Docker URLs to external URLs accessible from browser"""
        if "host.docker.internal" in url:
            # TODO: properly handle different envs
            return url.replace("host.docker.internal", "localhost")
        return url

    async def upload_generated_image(
        self,
        image_data: bytes,
        original_filename: str,
    ) -> Optional[str]:
        try:
            file_path = self._get_file_path("generated", original_filename)

            response = self.client.storage.from_(self.bucket_name).upload(
                path=file_path,
                file=image_data,
                file_options={
                    "content-type": self._get_content_type(original_filename),
                },
            )

            public_url_response = self.client.storage.from_(
                self.bucket_name
            ).create_signed_url(
                path=file_path,
                expires_in=60 * 60 * 24 * 7,
            )

            # Convert the URL for client access
            signed_url = public_url_response["signedURL"]
            return self._convert_url_for_client(signed_url)

        except Exception as e:
            logger.error(f"Error uploading generated image: {e}")
            return None

    async def download_image(self, file_path: str) -> Optional[bytes]:
        try:
            response = self.client.storage.from_(self.bucket_name).download(file_path)
            return response
        except Exception as e:
            logger.error(f"Error downloading image: {e}")
            return None

    async def delete_image(self, file_path: str) -> bool:
        try:
            self.client.storage.from_(self.bucket_name).remove([file_path])
            return True
        except Exception as e:
            logger.error(f"Error deleting image: {e}")
            return False

    def get_public_url(self, file_path: str) -> str:
        url = self.client.storage.from_(self.bucket_name).get_public_url(file_path)
        return self._convert_url_for_client(url)

    def _get_content_type(self, filename: str) -> str:
        """Determine content type from filename"""
        ext = Path(filename).suffix.lower()
        content_types = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".gif": "image/gif",
            ".webp": "image/webp",
            ".svg": "image/svg+xml",
        }
        return content_types.get(ext, "application/octet-stream")


supabase_storage = SupabaseStorageService()
