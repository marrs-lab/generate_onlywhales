import torch
from PIL import Image
from transformers import CLIPProcessor, CLIPModel
from typing import Optional
from pathlib import Path
from logging import getLogger
import requests
from io import BytesIO
from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import UUID
from decimal import Decimal

from app.core.settings import settings
from app.config import BASE_DIR
from app.db.supabase import SupabaseImagesRepository as ImagesRepository
from app.models.enum_types import PublicImageStatusEnum
from app.models.images_model import ImagesUpdate

logger = getLogger(__name__)


class ClipService:
    """CLIP Service for evaluating images against whale species centroid.

    This service loads the CLIP model once on initialization and provides
    methods to evaluate images for whale content.
    """

    def __init__(self, images_repository: Optional[ImagesRepository] = None):
        # CLIP Model settings
        clip_model_name: str = "openai/clip-vit-base-patch32"
        clip_threshold: float = 0.5
        clip_centroid_path: str = "whale_species_centroid.pt"
        clip_device: str = "cpu"  # mps, cuda, or cpu

        self.images_repository = images_repository or ImagesRepository()
        self.threshold = clip_threshold
        self.device = clip_device
        self.clip_model_name = clip_model_name

        logger.info(f"Initializing CLIP service on device: {self.device}")

        # Load CLIP model and processor
        self.model = CLIPModel.from_pretrained(clip_model_name).to(self.device)  # type: ignore
        self.processor = CLIPProcessor.from_pretrained(clip_model_name)
        self.model.eval()  # Set to evaluation mode

        # Load whale species centroid
        centroid_path = BASE_DIR / clip_centroid_path
        if not centroid_path.exists():
            raise FileNotFoundError(
                f"Whale species centroid not found at {centroid_path}. "
                "Please run scripts/create_whale_centroid.py first."
            )

        self.whale_centroid = torch.load(centroid_path, map_location=self.device)
        logger.info(f"Loaded whale centroid from {centroid_path}")
        logger.info(
            f"CLIP service initialized successfully with threshold={self.threshold}"
        )

    def _load_image_from_url(self, image_url: str) -> Image.Image:
        """Download and load an image from a URL."""
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
            }
            response = requests.get(image_url, timeout=30, headers=headers)
            response.raise_for_status()
            image = Image.open(BytesIO(response.content)).convert("RGB")
            return image
        except Exception as e:
            logger.error(f"Failed to load image from URL {image_url}: {e}")
            raise ValueError(f"Could not load image from URL: {str(e)}")

    def _compute_image_embedding(self, image: Image.Image) -> torch.Tensor:
        """Compute normalized CLIP embedding for an image."""
        with torch.no_grad():
            inputs = self.processor(images=image, return_tensors="pt")  # type: ignore
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            image_features = self.model.get_image_features(**inputs)
            # Normalize the embedding
            image_features = image_features / image_features.norm(dim=-1, keepdim=True)
        return image_features

    def _compute_similarity(self, image_embedding: torch.Tensor) -> float:
        """Compute cosine similarity between image embedding and whale centroid."""
        # Ensure centroid is normalized
        normalized_centroid = self.whale_centroid / self.whale_centroid.norm(
            dim=-1, keepdim=True
        )

        # Compute cosine similarity
        similarity = torch.cosine_similarity(
            image_embedding, normalized_centroid, dim=-1
        )

        return similarity.item()

    def evaluate_image(self, image_url: str) -> tuple[float, bool]:
        """Evaluate an image and return the CLIP score and whether it passes.

        Args:
            image_url: URL of the image to evaluate

        Returns:
            Tuple of (clip_score, passes_threshold)
        """
        try:
            # Load image
            image = self._load_image_from_url(image_url)

            # Compute embedding
            embedding = self._compute_image_embedding(image)

            # Compute similarity score
            score = self._compute_similarity(embedding)

            # Check if passes threshold
            passes = score >= self.threshold

            logger.info(f"Image evaluation: score={score:.4f}, passes={passes}")

            return (score, passes)

        except Exception as e:
            logger.error(f"Error evaluating image: {e}")
            raise

    async def evaluate_and_update_image(
        self, image_id: UUID, image_url: str
    ) -> tuple[float, PublicImageStatusEnum]:
        """Evaluate an image and update its status in the database.

        Args:
            image_id: UUID of the image record
            image_url: URL of the image to evaluate

        Returns:
            Tuple of (clip_score, new_status)
        """
        try:
            score, passes = self.evaluate_image(image_url)

            new_status = (
                PublicImageStatusEnum.CLIP_PASSED
                if passes
                else PublicImageStatusEnum.CLIP_FAILED
            )

            image = await self.images_repository.get_by_id(image_id)
            if not image:
                raise ValueError(f"Image with ID {image_id} not found")

            update_data = ImagesUpdate(
                clip_score=Decimal(str(score)),
                clip_scored_at=datetime.now(tz=ZoneInfo("UTC")),
                clip_model_version=self.clip_model_name,
                status=new_status,
            )

            updated_image = await self.images_repository.update(image_id, update_data)

            logger.info(
                f"Updated image {image_id}: score={score:.4f}, status={new_status}"
            )

            return (score, new_status)

        except Exception as e:
            logger.error(f"Error in evaluate_and_update_image: {e}")
            raise


_clip_service_instance: Optional[ClipService] = None


def get_clip_service_instance() -> ClipService:
    global _clip_service_instance
    if _clip_service_instance is None:
        _clip_service_instance = ClipService()
    return _clip_service_instance
