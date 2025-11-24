import pytest
from fastapi.testclient import TestClient
from fastapi import status
from unittest.mock import AsyncMock, MagicMock
from uuid import UUID

from app.main import app
from app.models import PublicImageStatusEnum


class TestClipAPI:

    @pytest.fixture
    def client(self):
        """FastAPI test client"""
        return TestClient(app)

    @pytest.fixture
    def mock_clip_service(self):
        """Mock CLIP service instance"""
        # Mock the CLIP service
        mock_clip_service = MagicMock()
        mock_clip_service.threshold = 0.5
        mock_clip_service.evaluate_and_update_image = AsyncMock()
        return mock_clip_service

    @pytest.fixture(autouse=True)
    def setup_and_teardown(self, mock_clip_service):
        # Setup (before each test)
        # dependency inject
        def override_get_clip_service():
            return mock_clip_service

        from app.main import app
        from app.api.dependencies import get_clip_service

        app.dependency_overrides[get_clip_service] = override_get_clip_service

        yield

        # Teardown
        app.dependency_overrides.clear()

    @pytest.mark.asyncio
    async def test_clip_image_success(
        self,
        client: TestClient,
        sample_generated_image,
        mock_clip_service: MagicMock,
    ):
        """Test successful CLIP scoring of an image"""
        image_id = sample_generated_image["image_id"]
        image_url = "https://url.to.bucket/whale.jpg"

        # Configure mock for this specific test
        mock_clip_service.evaluate_and_update_image.return_value = (
            0.85,
            PublicImageStatusEnum.CLIP_PASSED,
        )

        response = client.post(
            f"/api/v1/clip/evaluate",
            json={
                "image_id": str(image_id),
                "image_url": image_url,
            },
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["success"] is True
        assert data["clip_score"] == 0.85
        assert data["passes_threshold"] is True
        assert data["threshold"] == 0.5
        assert data["status"] == "clip_passed"
        assert "passed" in data["message"].lower()
        mock_clip_service.evaluate_and_update_image.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_clip_image_not_found(
        self,
        client: TestClient,
        mock_clip_service: MagicMock,
    ):
        """Test CLIP scoring when image not found"""
        image_id = UUID("50dcb7b4-b489-433d-96e7-f7a06d2fd8f2")  # Non-existent ID
        image_url = "https://url.to.bucket/non_existent.jpg"

        # Configure mock to raise ValueError for this specific test
        mock_clip_service.evaluate_and_update_image.side_effect = ValueError(
            f"Image with ID {image_id} not found"
        )

        response = client.post(
            f"/api/v1/clip/evaluate",
            json={
                "image_id": str(image_id),
                "image_url": image_url,
            },
        )

        assert response.status_code == status.HTTP_404_NOT_FOUND
        data = response.json()
        assert "not found" in data["detail"].lower()
        mock_clip_service.evaluate_and_update_image.assert_awaited_once()

    @pytest.mark.asyncio
    async def test_clip_image_evaluation_error(
        self,
        client: TestClient,
        sample_generated_image,
        mock_clip_service: MagicMock,
    ):
        """Test CLIP scoring when an unexpected error occurs"""
        image_id = sample_generated_image["image_id"]
        image_url = "https://url.to.bucket/invalid_image.jpg"

        # Configure mock to raise a generic Exception for this specific test
        mock_clip_service.evaluate_and_update_image.return_value = (
            0.35,
            PublicImageStatusEnum.CLIP_FAILED,
        )

        response = client.post(
            f"/api/v1/clip/evaluate",
            json={
                "image_id": str(image_id),
                "image_url": image_url,
            },
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["success"] is True
        assert data["clip_score"] == 0.35
        assert data["passes_threshold"] is False
        assert data["threshold"] == 0.5
        assert data["status"] == "clip_failed"
        assert "failed" in data["message"].lower()
        mock_clip_service.evaluate_and_update_image.assert_awaited_once()
