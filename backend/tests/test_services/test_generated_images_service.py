import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import UUID, uuid4
from PIL import Image
from io import BytesIO

from app.services.generated_images_service import GeneratedImagesService
from app.models import (
    GeneratedImages,
    Images,
    Prompts,
    WhaleSpecies,
    PublicImageStatusEnum,
)


class TestGeneratedImagesService:

    @pytest.fixture
    def mock_generated_images_repo(self):
        """Mock generated images repository"""
        return AsyncMock()

    @pytest.fixture
    def mock_prompts_repo(self):
        """Mock prompts repository"""
        return AsyncMock()

    @pytest.fixture
    def mock_images_repo(self):
        """Mock images repository"""
        return AsyncMock()

    @pytest.fixture
    def mock_whale_species_repo(self):
        """Mock whale species repository"""
        return AsyncMock()

    @pytest.fixture
    def generated_images_service(
        self,
        mock_generated_images_repo,
        mock_prompts_repo,
        mock_images_repo,
        mock_whale_species_repo,
    ):
        """Create GeneratedImagesService with mocked dependencies"""
        return GeneratedImagesService(
            repository=mock_generated_images_repo,
            prompts_repo=mock_prompts_repo,
            images_repo=mock_images_repo,
            whale_species_repo=mock_whale_species_repo,
        )

    @pytest.fixture
    def sample_pil_image(self):
        """Create a sample PIL Image for testing"""
        img = Image.new("RGB", (100, 100), color="blue")
        return img

    @pytest.mark.asyncio
    @patch("app.services.generated_images_service.host_model_service")
    @patch("app.services.generated_images_service.supabase_storage")
    async def test_generate_and_save_image_success(
        self,
        mock_storage,
        mock_host_model,
        generated_images_service,
        mock_generated_images_repo,
        mock_prompts_repo,
        mock_images_repo,
        mock_whale_species_repo,
        sample_whale_species,
        sample_image,
        sample_prompt,
        sample_generated_image,
        sample_pil_image,
    ):
        """Test successful image generation and save"""
        # Setup
        user_id = UUID("d49e599f-9522-4283-bba4-54accd757264")
        prompt_text = "Humpback whale"
        species_name = "Humpback Whale"
        public_url = "https://example.com/generated.jpg"

        # Mock model generation - returns tuple of (image, generation_params)
        generation_params = {
            "model": "test-model",
            "guidance_scale": 7.5,
            "num_inference_steps": 50,
            "seed": 12345,
            "prompt": prompt_text,
        }
        mock_host_model.generate_image = AsyncMock(
            return_value=(sample_pil_image, generation_params)
        )

        # Mock storage upload
        mock_storage.upload_generated_image = AsyncMock(return_value=public_url)

        # Mock whale species lookup
        species = WhaleSpecies(**sample_whale_species)
        mock_whale_species_repo.get_by_name.return_value = species

        # Mock database inserts
        mock_prompts_repo.insert.return_value = Prompts(**sample_prompt)
        mock_images_repo.insert.return_value = Images(**sample_image)
        mock_generated_images_repo.insert.return_value = GeneratedImages(
            **sample_generated_image
        )

        # Execute
        result = await generated_images_service.generate_and_save_image(
            prompt_text=prompt_text,
            user_id=user_id,
            species_name=species_name,
            is_freeform=True,
        )

        # Assert
        assert result is not None
        generated_image, url = result
        assert isinstance(generated_image, GeneratedImages)
        assert url == public_url
        mock_host_model.generate_image.assert_called_once_with(prompt_text)
        mock_storage.upload_generated_image.assert_called_once()
        mock_whale_species_repo.get_by_name.assert_called_once_with(species_name)
        mock_prompts_repo.insert.assert_called_once()
        mock_images_repo.insert.assert_called_once()
        mock_generated_images_repo.insert.assert_called_once()

    @pytest.mark.asyncio
    @patch("app.services.generated_images_service.host_model_service")
    async def test_generate_and_save_image_inference_fails(
        self, mock_host_model, generated_images_service
    ):
        """Test when image inference fails"""
        # Setup
        user_id = uuid4()
        prompt_text = "A whale"
        mock_host_model.generate_image.return_value = None

        # Execute
        result = await generated_images_service.generate_and_save_image(
            prompt_text=prompt_text, user_id=user_id
        )

        # Assert
        assert result is None
        mock_host_model.generate_image.assert_called_once_with(prompt_text)
