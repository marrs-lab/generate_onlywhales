from abc import ABC, abstractmethod
from typing import Optional
from logging import getLogger
from PIL.Image import Image as InferenceImage
from huggingface_hub import InferenceClient

from app.core.settings import settings

logger = getLogger(__name__)


class HostModelService(ABC):
    """Abstract base class for image generation model hosting services"""

    @abstractmethod
    async def generate_image(self, prompt: str) -> Optional[InferenceImage]:
        pass


class HuggingFaceHostService(HostModelService):
    """HuggingFace Inference API implementation"""

    def __init__(self, api_token: Optional[str] = None):
        self.api_token = api_token or settings.hf_token
        self.api_url = "https://router.huggingface.co/fal-ai/fal-ai/fast-sdxl"

    async def generate_image(self, prompt: str) -> Optional[InferenceImage]:
        if not self.api_token:
            logger.error("HuggingFace API token not configured")
            return None

        try:
            # TODO: enhanced_prompt = f"Image of a whale in the ocean, high quality, detailed, realistic, {prompt}"
            enhanced_prompt = prompt  # Let researchers have full control

            client = InferenceClient(
                provider="fal-ai",
                api_key=settings.hf_token,
            )

            image: InferenceImage = client.text_to_image(
                enhanced_prompt,
                model="MaxTGH/drone-humpback-whale-lora-advanced-lr2",
            )

            return image
        except Exception as e:
            logger.error(f"Error generating image with HuggingFace: {e}")
            return None


class ReplicateHostService(HostModelService):
    pass


def get_host_model_service(provider: str = "huggingface") -> HostModelService:
    providers = {
        "huggingface": HuggingFaceHostService,
        # TODO: add replicate later
    }

    service_class = providers.get(provider.lower().strip())
    if not service_class:
        raise ValueError(f"Unknown provider: {provider}")

    return service_class()


host_model_service = get_host_model_service("huggingface")
