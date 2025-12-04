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
        self.training_bucket = "training-files"
        self._bucket_verified = False
        self._training_bucket_verified = False

    def _get_file_path(self, folder: str, filename: str) -> str:
        ext = Path(filename).suffix or ".jpg"
        unique_name = f"{uuid.uuid4()}{ext}"
        return f"{folder}/{unique_name}"

    def _convert_url_for_client(self, url: str) -> str:
        """
        Convert internal URLs to client-accessible URLs based on environment.

        In development with Docker, converts host.docker.internal to localhost.
        In production, returns URL as-is (assumes proper DNS/networking).
        """
        if settings.environment == "development":
            if "host.docker.internal" in url:
                return url.replace("host.docker.internal", "localhost")
            # Also handle 127.0.0.1 to localhost for consistency
            if "127.0.0.1" in url:
                return url.replace("127.0.0.1", "localhost")
        return url

    def _upload_and_sign(self, folder: str, image_data: bytes, original_filename: str) -> Optional[str]:
        try:
            if not self.ensure_bucket_ready():
                return None
            file_path = self._get_file_path(folder, original_filename)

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
            logger.error("Error uploading image to storage: %s", e)
            return None

    async def upload_generated_image(
        self,
        image_data: bytes,
        original_filename: str,
    ) -> Optional[str]:
        return self._upload_and_sign("generated", image_data, original_filename)

    async def upload_user_image(
        self,
        image_data: bytes,
        original_filename: str,
    ) -> Optional[str]:
        return self._upload_and_sign("uploads", image_data, original_filename)

    async def download_image(self, file_path: str) -> Optional[bytes]:
        try:
            if not self.ensure_bucket_ready():
                return None
            response = self.client.storage.from_(self.bucket_name).download(file_path)
            return response
        except Exception as e:
            logger.error(f"Error downloading image: {e}")
            return None

    async def delete_image(self, file_path: str) -> bool:
        try:
            if not self.ensure_bucket_ready():
                return False
            self.client.storage.from_(self.bucket_name).remove([file_path])
            return True
        except Exception as e:
            logger.error(f"Error deleting image: {e}")
            return False

    def get_public_url(self, file_path: str) -> str:
        if not self.ensure_bucket_ready():
            raise RuntimeError("Storage bucket is not available")
        url = self.client.storage.from_(self.bucket_name).get_public_url(file_path)
        return self._convert_url_for_client(url)

    def ensure_bucket_ready(self, *, force: bool = False) -> bool:
        """Create the storage bucket if it does not already exist."""

        if self._bucket_verified and not force:
            return True

        try:
            response = self.client.storage.list_buckets()
            buckets = getattr(response, "data", response) or []
            bucket_names = set()
            for bucket in buckets:
                if isinstance(bucket, dict):
                    name = bucket.get("name")
                else:
                    name = getattr(bucket, "name", None)
                if name:
                    bucket_names.add(name)
            if self.bucket_name not in bucket_names:
                create_response = self.client.storage.create_bucket(
                    self.bucket_name,
                    options={"public": True},
                )
                error = getattr(create_response, "error", None)
                if error:
                    logger.error(
                        "Failed to create storage bucket '%s': %s",
                        self.bucket_name,
                        error,
                    )
                    return False

            self._bucket_verified = True
            return True
        except Exception as exc:
            logger.error(
                "Unable to verify storage bucket '%s': %s",
                self.bucket_name,
                exc,
            )
            return False

    def ensure_training_bucket_ready(self, *, force: bool = False) -> bool:
        """Create the training storage bucket if it does not already exist."""
        if self._training_bucket_verified and not force:
            return True

        try:
            response = self.client.storage.list_buckets()
            buckets = getattr(response, "data", response) or []
            bucket_names = set()
            for bucket in buckets:
                if isinstance(bucket, dict):
                    name = bucket.get("name")
                else:
                    name = getattr(bucket, "name", None)
                if name:
                    bucket_names.add(name)
            if self.training_bucket not in bucket_names:
                create_response = self.client.storage.create_bucket(
                    self.training_bucket,
                    options={"public": True},
                )
                error = getattr(create_response, "error", None)
                if error:
                    logger.error(
                        "Failed to create training bucket '%s': %s",
                        self.training_bucket,
                        error,
                    )
                    return False
                logger.info(f"Created training bucket: {self.training_bucket}")

            self._training_bucket_verified = True
            return True
        except Exception as exc:
            logger.error(
                "Unable to verify training bucket '%s': %s",
                self.training_bucket,
                exc,
            )
            return False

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
            ".safetensors": "application/octet-stream",
            ".zip": "application/octet-stream",
        }
        return content_types.get(ext, "application/octet-stream")

    # LoRA Training Support - Added 2024-12-01
    async def upload_lora_weights(
        self,
        weights_data: bytes,
        user_id: str,
        model_name: str,
    ) -> Optional[str]:
        """
        Upload LoRA weights to storage.

        Args:
            weights_data: Raw bytes of the .safetensors file
            user_id: User ID for organizing storage
            model_name: Name of the model (used in path)

        Returns:
            Public URL of the uploaded file
        """
        folder = f"lora_weights/{user_id}"
        filename = f"{model_name}.safetensors"
        return self._upload_and_sign(folder, weights_data, filename)

    async def upload_training_images_zip(
        self,
        zip_data: bytes,
        user_id: str,
        job_id: str,
    ) -> Optional[str]:
        """
        Upload training images ZIP file to storage.

        Args:
            zip_data: Raw bytes of the ZIP file
            user_id: User ID for organizing storage
            job_id: Training job ID

        Returns:
            Public URL of the uploaded ZIP file
        """
        try:
            # Ensure training bucket exists
            if not self.ensure_training_bucket_ready():
                logger.error("Training bucket not available")
                return None

            folder = f"{user_id}"
            file_path = f"{folder}/{job_id}.zip"

            response = self.client.storage.from_(self.training_bucket).upload(
                path=file_path,
                file=zip_data,
                file_options={"content-type": "application/zip"},
            )

            public_url_response = self.client.storage.from_(
                self.training_bucket
            ).create_signed_url(
                path=file_path,
                expires_in=60 * 60 * 24 * 7,
            )

            signed_url = public_url_response["signedURL"]
            return self._convert_url_for_client(signed_url)

        except Exception as e:
            logger.error("Error uploading ZIP to training bucket: %s", e)
            return None

    async def upload_training_image(
        self,
        image_data: bytes,
        user_id: str,
        job_id: str,
        original_filename: str,
    ) -> Optional[str]:
        """
        Upload a single training image to storage.

        Args:
            image_data: Raw bytes of the image
            user_id: User ID for organizing storage
            job_id: Training job ID
            original_filename: Original filename (for extension)

        Returns:
            Public URL of the uploaded image
        """
        folder = f"training_images/{user_id}/{job_id}"
        return self._upload_and_sign(folder, image_data, original_filename)


supabase_storage = SupabaseStorageService()
