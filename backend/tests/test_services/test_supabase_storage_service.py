import pytest
from unittest.mock import MagicMock, Mock, patch, AsyncMock
from pathlib import Path

from app.services.supabase_storage_service import SupabaseStorageService


class TestSupabaseStorageService:
    @pytest.fixture
    def mock_supabase_client(self):
        """Create a mock Supabase client"""
        mock_client = MagicMock()

        mock_storage = MagicMock()
        mock_bucket = MagicMock()

        mock_client.storage = mock_storage
        mock_storage.from_.return_value = mock_bucket

        return mock_client, mock_bucket

    @pytest.fixture
    def storage_service(self, mock_supabase_client):
        """Create SupabaseStorageService with mocked client"""
        mock_client, _ = mock_supabase_client
        service = SupabaseStorageService()
        service.client = mock_client
        # Skip bucket verification in tests
        service._bucket_verified = True
        return service

    def test_get_file_path(self, storage_service):
        """Test _get_file_path generates correct path with UUID"""
        folder = "generated"
        filename = "test_image.jpg"

        result = storage_service._get_file_path(folder, filename)

        assert result.startswith(f"{folder}/")
        assert result.endswith(".jpg")

    def test_get_file_path_preserves_extension(self, storage_service):
        """Test that file extension is preserved"""
        extensions = [".jpg", ".png", ".gif", ".webp"]

        for ext in extensions:
            result = storage_service._get_file_path("test", f"image{ext}")
            assert result.endswith(ext)

    def test_get_file_path_defaults_to_jpg(self, storage_service):
        """Test that files without extension default to .jpg"""
        result = storage_service._get_file_path("test", "image_no_extension")

        assert result.endswith(".jpg")

    def test_convert_url_for_client_localhost(self, storage_service):
        """Test URL conversion from Docker to localhost"""
        docker_url = "http://host.docker.internal:54321/storage/v1/object/image.jpg"

        result = storage_service._convert_url_for_client(docker_url)

        assert "localhost" in result
        assert "host.docker.internal" not in result
        assert result == "http://localhost:54321/storage/v1/object/image.jpg"

    def test_convert_url_for_client_no_change(self, storage_service):
        """Test URL conversion leaves non-Docker URLs unchanged"""
        public_url = "https://example.com/storage/image.jpg"

        result = storage_service._convert_url_for_client(public_url)

        assert result == public_url

    @pytest.mark.asyncio
    async def test_upload_generated_image_success(
        self, storage_service, mock_supabase_client
    ):
        """Test successful image upload"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.upload.return_value = {"path": "generated/test.jpg"}
        mock_bucket.create_signed_url.return_value = {
            "signedURL": "http://localhost:54321/storage/v1/object/sign/Images/generated/test.jpg?token=abc123"
        }

        image_data = b"fake image data"
        filename = "test_image.jpg"

        result = await storage_service.upload_generated_image(image_data, filename)

        assert result is not None
        assert "localhost" in result
        assert "token=abc123" in result
        mock_bucket.upload.assert_called_once()
        mock_bucket.create_signed_url.assert_called_once()

    @pytest.mark.asyncio
    async def test_upload_generated_image_failure(
        self, storage_service, mock_supabase_client
    ):
        """Test image upload failure handling"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.upload.side_effect = Exception("Upload failed")

        image_data = b"fake image data"
        filename = "test_image.jpg"

        result = await storage_service.upload_generated_image(image_data, filename)

        assert result is None

    @pytest.mark.asyncio
    async def test_upload_generated_image_content_type(
        self, storage_service, mock_supabase_client
    ):
        """Test that correct content type is set during upload"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.upload.return_value = {"path": "generated/test.png"}
        mock_bucket.create_signed_url.return_value = {
            "signedURL": "http://localhost:54321/storage/test.png"
        }

        image_data = b"fake png data"
        filename = "test_image.png"

        await storage_service.upload_generated_image(image_data, filename)

        call_args = mock_bucket.upload.call_args
        assert call_args[1]["file_options"]["content-type"] == "image/png"

    @pytest.mark.asyncio
    async def test_download_image_success(self, storage_service, mock_supabase_client):
        """Test successful image download"""
        _, mock_bucket = mock_supabase_client

        expected_data = b"image content"
        mock_bucket.download.return_value = expected_data

        result = await storage_service.download_image("generated/test.jpg")

        assert result == expected_data
        mock_bucket.download.assert_called_once_with("generated/test.jpg")

    @pytest.mark.asyncio
    async def test_download_image_failure(self, storage_service, mock_supabase_client):
        """Test image download failure handling"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.download.side_effect = Exception("Download failed")

        result = await storage_service.download_image("generated/test.jpg")

        assert result is None

    @pytest.mark.asyncio
    async def test_delete_image_success(self, storage_service, mock_supabase_client):
        """Test successful image deletion"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.remove.return_value = {"message": "deleted"}

        result = await storage_service.delete_image("generated/test.jpg")

        assert result is True
        mock_bucket.remove.assert_called_once_with(["generated/test.jpg"])

    @pytest.mark.asyncio
    async def test_delete_image_failure(self, storage_service, mock_supabase_client):
        """Test image deletion failure handling"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.remove.side_effect = Exception("Delete failed")

        result = await storage_service.delete_image("generated/test.jpg")

        assert result is False

    def test_get_public_url(self, storage_service, mock_supabase_client):
        """Test getting public URL for a file"""
        _, mock_bucket = mock_supabase_client

        mock_bucket.get_public_url.return_value = (
            "http://host.docker.internal:54321/storage/v1/object/public/Images/test.jpg"
        )

        result = storage_service.get_public_url("generated/test.jpg")

        assert (
            result == "http://localhost:54321/storage/v1/object/public/Images/test.jpg"
        )
        mock_bucket.get_public_url.assert_called_once_with("generated/test.jpg")

    def test_get_content_type_jpg(self, storage_service):
        """Test content type detection for JPG files"""
        assert storage_service._get_content_type("image.jpg") == "image/jpeg"
        assert storage_service._get_content_type("image.jpeg") == "image/jpeg"

    def test_get_content_type_unknown(self, storage_service):
        """Test content type for unknown file types"""
        assert (
            storage_service._get_content_type("file.unknown")
            == "application/octet-stream"
        )

    def test_get_content_type_case_insensitive(self, storage_service):
        """Test content type detection is case-insensitive"""
        assert storage_service._get_content_type("IMAGE.JPG") == "image/jpeg"
        assert storage_service._get_content_type("IMAGE.PNG") == "image/png"

    def test_bucket_name_initialization(self, storage_service):
        """Test that bucket name is correctly initialized"""
        assert storage_service.bucket_name == "Images"
