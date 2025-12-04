from abc import ABC, abstractmethod
from typing import Optional, Tuple, Dict, Any
from logging import getLogger
from PIL.Image import Image as InferenceImage
from PIL import Image
from huggingface_hub import InferenceClient
import replicate
import requests
from io import BytesIO

from app.core.settings import settings

logger = getLogger(__name__)


class ModelInferenceError(RuntimeError):
    """Raised when a downstream model provider fails."""

    def __init__(self, message: str, status_code: int = 502):
        super().__init__(message)
        self.status_code = status_code


class HostModelService(ABC):
    """Abstract base class for image generation model hosting services"""

    @abstractmethod
    async def generate_image(
        self, prompt: str
    ) -> Optional[Tuple[InferenceImage, Dict[str, Any]]]:
        """
        Generate an image from a text prompt.

        Args:
            prompt: Text description for image generation

        Returns:
            Tuple of (generated_image, generation_parameters) or None if failed
            generation_parameters includes: model, guidance_scale, steps, seed, etc.
        """
        pass


class HuggingFaceHostService(HostModelService):
    """HuggingFace Inference API implementation"""

    def __init__(self, api_token: Optional[str] = None):
        self.api_token = api_token or settings.hf_token
        self.api_url = "https://router.huggingface.co/fal-ai/fal-ai/fast-sdxl"
        self.model_id = "MaxTGH/drone-humpback-whale-lora-advanced-lr2"

    async def generate_image(
        self, prompt: str
    ) -> Optional[Tuple[InferenceImage, Dict[str, Any]]]:
        if not self.api_token:
            logger.error("HuggingFace API token not configured")
            return None

        try:
            # Let researchers have full control over prompts
            # TODO: Could add optional enhancement for specific use cases
            enhanced_prompt = prompt

            # Define generation parameters
            # Note: HuggingFace Inference API may use default values for these
            generation_params = {
                "model": self.model_id,
                "provider": "fal-ai",
                "guidance_scale": 7.5,  # Default CFG scale
                "num_inference_steps": 30,  # Default steps for fast-sdxl
                "seed": None,  # Random seed (not controlled in this API)
                "prompt": enhanced_prompt,
            }

            client = InferenceClient(
                provider="fal-ai",
                api_key=settings.hf_token,
            )

            # Generate image
            # Note: The HuggingFace Inference client doesn't expose all parameters
            # For more control, consider using the Replicate API
            image: InferenceImage = client.text_to_image(
                enhanced_prompt,
                model=self.model_id,
            )

            logger.info(
                f"Image generated successfully with model: {self.model_id}, "
                f"prompt length: {len(prompt)} chars"
            )

            return (image, generation_params)

        except Exception as e:
            logger.error(f"Error generating image with HuggingFace: {e}")
            raise ModelInferenceError(
                "HuggingFace generation failed; see server logs for details."
            ) from e


class ReplicateHostService(HostModelService):
    """Replicate API implementation for image generation"""

    def __init__(self, api_token: Optional[str] = None):
        self.api_token = api_token or settings.replicate_api_token
        self._client: Optional[replicate.Client] = None
        if self.api_token:
            # Explicit client avoids relying on environment variables at request time.
            self._client = replicate.Client(api_token=self.api_token)

    async def generate_image(
        self, prompt: str
    ) -> Optional[Tuple[InferenceImage, Dict[str, Any]]]:
        if not self.api_token:
            logger.error("Replicate API token not configured")
            return None
        if not self._client:
            logger.error("Replicate client failed to initialize")
            return None

        try:
            logger.info(f"Generating image with Replicate: {prompt}")

            # Use configurable model from settings
            model_id = settings.replicate_model

            generation_params: Dict[str, Any] = {
                "model": model_id,
                "guidance_scale": 7.5,
                "num_inference_steps": 50,
                "width": 1024,
                "height": 1024,
                "seed": None,
                "prompt": prompt,
            }

            logger.info(f"Running inference on model: {model_id}")

            # Check if this is a deployment (format: owner/name without version)
            # Deployments don't have a version hash after ":"
            is_deployment = ":" not in model_id

            if is_deployment:
                # Use deployment API
                logger.info(f"Using deployment API for: {model_id}")
                deployment = self._client.deployments.get(model_id)
                prediction = deployment.predictions.create(
                    input={
                        "prompt": generation_params["prompt"],
                        "num_outputs": 1,
                        "width": generation_params["width"],
                        "height": generation_params["height"],
                        "num_inference_steps": generation_params["num_inference_steps"],
                        "guidance_scale": generation_params["guidance_scale"],
                    }
                )
                # Wait for prediction to complete
                prediction.wait()
                output = prediction.output
            else:
                # Use regular model API for versioned models
                logger.info(f"Using model API for: {model_id}")
                output = self._client.run(
                    model_id,
                    input={
                        "prompt": generation_params["prompt"],
                        "num_outputs": 1,
                        "width": generation_params["width"],
                        "height": generation_params["height"],
                        "num_inference_steps": generation_params["num_inference_steps"],
                        "guidance_scale": generation_params["guidance_scale"],
                    }
                )
                # replicate.run() returns an iterator of FileOutput objects, need to materialize and convert to strings
                output = [str(item) for item in output]

            # Output is a list of URLs
            if not output or len(output) == 0:
                logger.error("No output from Replicate")
                return None

            image_url = output[0]
            logger.info(f"Image generated, downloading from: {image_url}")

            # Download the image
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()

            # Convert to PIL Image
            image = Image.open(BytesIO(response.content))
            return image, generation_params

        except replicate.exceptions.ReplicateError as exc:
            logger.error(
                "Replicate API returned an error (status %s): %s",
                exc.status,
                exc.detail or exc.title,
            )
            raise ModelInferenceError(
                exc.detail or exc.title or "Replicate request failed.",
                status_code=exc.status or 502,
            ) from exc
        except Exception as e:
            logger.error(f"Error generating image with Replicate: {e}", exc_info=True)
            raise ModelInferenceError(
                "Unexpected Replicate failure; see server logs for details."
            ) from e

    # LoRA Generation Support - Added 2024-12-01
    async def generate_image_with_lora(
        self,
        prompt: str,
        lora_weights_url: str,
        model_type: str,
        lora_scale: float = 0.8,
    ) -> Optional[Tuple[InferenceImage, Dict[str, Any]]]:
        """
        Generate an image using a custom LoRA model.

        Args:
            prompt: Text description for image generation
            lora_weights_url: URL to LoRA weights (HuggingFace or Supabase storage)
            model_type: 'flux' or 'sdxl'
            lora_scale: LoRA strength (0.0-1.0), default 0.8

        Returns:
            Tuple of (generated_image, generation_parameters) or None if failed
        """
        if not self.api_token or not self._client:
            logger.error("Replicate client not initialized")
            return None

        if not lora_weights_url:
            logger.error("lora_weights_url is None, falling back to default generation")
            return await self.generate_image(prompt)

        try:
            logger.info(f"Generating image with LoRA: {lora_weights_url[:50]}...")

            if model_type == "flux":
                # Use Flux Dev LoRA model
                model_id = settings.flux_dev_lora_model

                generation_params: Dict[str, Any] = {
                    "model": model_id,
                    "lora_weights": lora_weights_url,
                    "lora_scale": lora_scale,
                    "num_inference_steps": 28,
                    "guidance_scale": 3.5,
                    "prompt": prompt,
                }

                logger.info(f"Running Flux LoRA inference: {model_id}")

                output = self._client.run(
                    model_id,
                    input={
                        "prompt": prompt,
                        "hf_lora": lora_weights_url,
                        "lora_scale": lora_scale,
                        "num_inference_steps": generation_params["num_inference_steps"],
                        "guidance_scale": generation_params["guidance_scale"],
                        "go_fast": True,
                        "output_format": "webp",
                    }
                )

            else:
                # SDXL - use base SDXL with LoRA URL
                # Note: Some SDXL models support dynamic LoRA loading
                model_id = settings.replicate_model  # Fall back to configured SDXL model

                generation_params = {
                    "model": model_id,
                    "lora_weights": lora_weights_url,
                    "lora_scale": lora_scale,
                    "num_inference_steps": 50,
                    "guidance_scale": 7.5,
                    "width": 1024,
                    "height": 1024,
                    "prompt": prompt,
                }

                logger.info(f"Running SDXL LoRA inference: {model_id}")

                # For SDXL, we may need to use a model that supports dynamic LoRA
                # If the model doesn't support lora_url, fall back to base generation
                try:
                    output = self._client.run(
                        model_id,
                        input={
                            "prompt": prompt,
                            "lora_url": lora_weights_url,
                            "lora_scale": lora_scale,
                            "num_outputs": 1,
                            "width": generation_params["width"],
                            "height": generation_params["height"],
                            "num_inference_steps": generation_params["num_inference_steps"],
                            "guidance_scale": generation_params["guidance_scale"],
                        }
                    )
                except Exception as lora_err:
                    # Fall back to regular generation if LoRA not supported
                    logger.warning(f"LoRA not supported by model, falling back: {lora_err}")
                    output = self._client.run(
                        model_id,
                        input={
                            "prompt": prompt,
                            "num_outputs": 1,
                            "width": generation_params["width"],
                            "height": generation_params["height"],
                            "num_inference_steps": generation_params["num_inference_steps"],
                            "guidance_scale": generation_params["guidance_scale"],
                        }
                    )

            # Process output
            output = [str(item) for item in output]

            if not output or len(output) == 0:
                logger.error("No output from LoRA generation")
                return None

            image_url = output[0]
            logger.info(f"LoRA image generated, downloading from: {image_url}")

            # Download the image
            response = requests.get(image_url, timeout=30)
            response.raise_for_status()

            # Convert to PIL Image
            image = Image.open(BytesIO(response.content))
            return image, generation_params

        except replicate.exceptions.ReplicateError as exc:
            logger.error(
                "Replicate LoRA API error (status %s): %s",
                exc.status,
                exc.detail or exc.title,
            )
            raise ModelInferenceError(
                exc.detail or exc.title or "LoRA generation failed.",
                status_code=exc.status or 502,
            ) from exc
        except Exception as e:
            logger.error(f"Error generating image with LoRA: {e}", exc_info=True)
            raise ModelInferenceError(
                "LoRA generation failed; see server logs for details."
            ) from e


def get_host_model_service(provider: str = "replicate") -> HostModelService:
    """
    Factory function to get the appropriate host model service.

    Args:
        provider: Either "huggingface" or "replicate"

    Returns:
        HostModelService instance
    """
    providers = {
        "huggingface": HuggingFaceHostService,
        "replicate": ReplicateHostService,
    }

    service_class = providers.get(provider.lower().strip())
    if not service_class:
        raise ValueError(f"Unknown provider: {provider}. Available: {list(providers.keys())}")

    return service_class()


# Use the provider specified in settings (default: replicate)
host_model_service = get_host_model_service(settings.model_provider)
