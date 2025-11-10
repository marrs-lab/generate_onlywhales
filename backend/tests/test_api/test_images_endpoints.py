import pytest
from fastapi.testclient import TestClient
from fastapi import status
from unittest.mock import AsyncMock, patch, MagicMock
from uuid import uuid4

from app.main import app
from app.models import Images, GeneratedImages


class TestImagesAPI:

    @pytest.fixture
    def client(self):
        """FastAPI test client"""
        return TestClient(app)

    @pytest.fixture
    def mock_user_id(self, sample_user):
        """Mock authenticated user ID"""
        return sample_user["id"]

    @pytest.mark.asyncio
    async def test_get_images_by_species_success(self, client, sample_image):
        """Test GET /api/v1/images/species with valid species"""
        images = [Images.model_validate(sample_image)]

        with patch("app.api.v1.endpoints.images.get_images_service") as mock_service:
            mock_svc = AsyncMock()
            mock_svc.get_images_for_species_name.return_value = images
            mock_service.return_value = mock_svc

            # Act
            response = client.get(
                "/api/v1/images/species",
                params={"species_name": "Humpback Whale", "amount": 4},
            )

            # Assert
            assert response.status_code == status.HTTP_200_OK
            data = response.json()
            assert "images" in data
            assert "total" in data
            assert data["total"] == 4
            assert len(data["images"]) == 4

    @pytest.mark.asyncio
    async def test_get_images_by_species_not_found(self, client):
        """Test GET /api/v1/images/species with non-existent species"""
        # Arrange
        with patch("app.api.v1.endpoints.images.get_images_service") as mock_service:
            mock_svc = AsyncMock()
            mock_svc.get_images_for_species_name.side_effect = Exception("Not found")
            mock_service.return_value = mock_svc

            # Act
            response = client.get(
                "/api/v1/images/species", params={"species_name": "Unknown Whale"}
            )

            # Assert
            assert response.status_code == status.HTTP_404_NOT_FOUND

    @pytest.mark.asyncio
    async def test_generate_image_success(
        self, client, mock_user_id, sample_generated_image, sample_image
    ):
        """Test POST /api/v1/images/generate with valid request"""
        # Arrange
        expected_url = sample_image["file_path"]
        mock_generated_image = GeneratedImages.model_validate(sample_generated_image)

        with patch(
            "app.api.v1.endpoints.images.generated_images_service"
        ) as mock_service:
            mock_service.generate_and_save_image = AsyncMock(
                return_value=(mock_generated_image, expected_url)
            )

            with patch(
                "app.api.v1.endpoints.images.get_current_user_id",
                return_value=mock_user_id,
            ):
                # Act
                response = client.post(
                    "/api/v1/images/generate",
                    json={
                        "prompt": "Humpback whale",
                        "species_name": "Humpback Whale",
                        "is_freeform": True,
                    },
                )

                assert response.status_code == status.HTTP_200_OK
                data = response.json()
                assert data["image_url"] == expected_url
                assert data["image_id"] == str(mock_generated_image.image_id)
                assert data["prompt_id"] == str(mock_generated_image.prompt_id)

    @pytest.mark.asyncio
    async def test_generate_image_service_failure(self, client, mock_user_id):
        """Test POST /api/v1/images/generate when service returns None"""
        # Arrange
        with patch(
            "app.api.v1.endpoints.images.generated_images_service"
        ) as mock_service:
            mock_service.generate_and_save_image = AsyncMock(return_value=None)

            with patch(
                "app.api.v1.endpoints.images.get_current_user_id",
                return_value=mock_user_id,
            ):
                # Act
                response = client.post(
                    "/api/v1/images/generate",
                    json={"prompt": "A whale", "is_freeform": True},
                )

                # Assert
                assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
                data = response.json()
                assert "detail" in data
                assert "Failed to generate image" in data["detail"]

    @pytest.mark.asyncio
    async def test_generate_image_exception_handling(self, client, mock_user_id):
        """Test POST /api/v1/images/generate handles unexpected errors"""
        # Arrange
        with patch(
            "app.api.v1.endpoints.images.generated_images_service"
        ) as mock_service:
            mock_service.generate_and_save_image = AsyncMock(
                side_effect=ValueError("Unexpected error")
            )

            with patch(
                "app.api.v1.endpoints.images.get_current_user_id",
                return_value=mock_user_id,
            ):
                # Act
                response = client.post(
                    "/api/v1/images/generate",
                    json={"prompt": "blah", "is_freeform": True},
                )

                # Assert
                assert response.status_code == status.HTTP_500_INTERNAL_SERVER_ERROR
                data = response.json()
                assert "detail" in data
                assert "error occurred during image generation" in data["detail"]
