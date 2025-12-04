"""
HuggingFace service for validating and importing LoRA models.
Added for LoRA training and model selection feature - 2024-12-01
"""
from __future__ import annotations
from typing import Optional, Dict, Any, Tuple
from logging import getLogger
from dataclasses import dataclass
import json

from huggingface_hub import HfApi, hf_hub_download
from huggingface_hub.utils import RepositoryNotFoundError, EntryNotFoundError

from app.core.settings import settings

logger = getLogger(__name__)


@dataclass
class HFValidationResult:
    """Result of validating a HuggingFace LoRA repository"""
    is_valid: bool
    model_type: Optional[str] = None  # 'flux' or 'sdxl'
    suggested_name: Optional[str] = None
    suggested_trigger_word: Optional[str] = None
    weights_file: Optional[str] = None
    error_message: Optional[str] = None
    repo_info: Optional[Dict[str, Any]] = None


class HuggingFaceService:
    """Service for validating and downloading HuggingFace LoRA models"""

    # Known file patterns for LoRA weights
    LORA_WEIGHT_PATTERNS = [
        "pytorch_lora_weights.safetensors",
        "lora_weights.safetensors",
        "adapter_model.safetensors",
        "lora.safetensors",
        "*.safetensors",  # Fallback to any safetensors file
    ]

    # Config files that indicate LoRA type
    CONFIG_FILES = [
        "adapter_config.json",
        "config.json",
    ]

    # Known Flux base model identifiers
    FLUX_INDICATORS = [
        "flux",
        "black-forest-labs",
        "FLUX",
    ]

    # Known SDXL base model identifiers
    SDXL_INDICATORS = [
        "sdxl",
        "stable-diffusion-xl",
        "stabilityai",
        "SDXL",
    ]

    def __init__(self):
        self.api = HfApi(token=settings.hf_token)

    async def validate_lora_repo(self, repo_id: str) -> HFValidationResult:
        """
        Validate that a HuggingFace repository contains a compatible LoRA model.

        Args:
            repo_id: HuggingFace repository ID (e.g., "fofr/flux-80s-cyberpunk")

        Returns:
            HFValidationResult with validation status and metadata
        """
        try:
            # Get repository info
            repo_info = self.api.repo_info(repo_id, repo_type="model")

            # List files in the repository
            files = self.api.list_repo_files(repo_id, repo_type="model")
            files_lower = [f.lower() for f in files]

            logger.info(f"Validating HF repo '{repo_id}', found {len(files)} files")

            # Check for LoRA weight files
            weights_file = self._find_weights_file(files)
            if not weights_file:
                return HFValidationResult(
                    is_valid=False,
                    error_message="No LoRA weights file (.safetensors) found in repository",
                )

            # Check for adapter config
            has_adapter_config = "adapter_config.json" in files_lower

            # Determine model type from config or file names
            model_type = await self._detect_model_type(repo_id, files, repo_info)

            # Extract suggested name from repo
            suggested_name = repo_id.split("/")[-1].replace("-", " ").title()

            # Try to extract trigger word from README or config
            trigger_word = await self._extract_trigger_word(repo_id, files)

            return HFValidationResult(
                is_valid=True,
                model_type=model_type,
                suggested_name=suggested_name,
                suggested_trigger_word=trigger_word,
                weights_file=weights_file,
                repo_info={
                    "id": repo_info.id,
                    "author": repo_info.author,
                    "downloads": getattr(repo_info, "downloads", None),
                    "likes": getattr(repo_info, "likes", None),
                    "has_adapter_config": has_adapter_config,
                },
            )

        except RepositoryNotFoundError:
            return HFValidationResult(
                is_valid=False,
                error_message=f"Repository '{repo_id}' not found on HuggingFace",
            )
        except Exception as e:
            logger.error(f"Error validating HF repo '{repo_id}': {e}")
            return HFValidationResult(
                is_valid=False,
                error_message=f"Error validating repository: {str(e)}",
            )

    def _find_weights_file(self, files: list[str]) -> Optional[str]:
        """Find the LoRA weights file in the repository"""
        files_lower = {f.lower(): f for f in files}

        # Check for common LoRA weight file names
        for pattern in self.LORA_WEIGHT_PATTERNS:
            if pattern == "*.safetensors":
                # Fallback: find any safetensors file
                for f in files:
                    if f.endswith(".safetensors"):
                        return f
            elif pattern.lower() in files_lower:
                return files_lower[pattern.lower()]

        return None

    async def _detect_model_type(
        self, repo_id: str, files: list[str], repo_info: Any
    ) -> str:
        """Detect whether the LoRA is for Flux or SDXL"""
        # Check repo tags
        tags = getattr(repo_info, "tags", []) or []
        tags_str = " ".join(tags).lower()

        for indicator in self.FLUX_INDICATORS:
            if indicator.lower() in tags_str:
                return "flux"

        for indicator in self.SDXL_INDICATORS:
            if indicator.lower() in tags_str:
                return "sdxl"

        # Check repo name/id
        repo_lower = repo_id.lower()
        for indicator in self.FLUX_INDICATORS:
            if indicator.lower() in repo_lower:
                return "flux"

        for indicator in self.SDXL_INDICATORS:
            if indicator.lower() in repo_lower:
                return "sdxl"

        # Try to read adapter_config.json for base model info
        if "adapter_config.json" in files:
            try:
                config_path = hf_hub_download(
                    repo_id, "adapter_config.json", token=settings.hf_token
                )
                with open(config_path, "r") as f:
                    config = json.load(f)

                base_model = config.get("base_model_name_or_path", "").lower()

                for indicator in self.FLUX_INDICATORS:
                    if indicator.lower() in base_model:
                        return "flux"

                for indicator in self.SDXL_INDICATORS:
                    if indicator.lower() in base_model:
                        return "sdxl"

            except Exception as e:
                logger.warning(f"Could not read adapter_config.json: {e}")

        # Default to flux (more common for newer models)
        logger.info(f"Could not determine model type for '{repo_id}', defaulting to 'flux'")
        return "flux"

    async def _extract_trigger_word(self, repo_id: str, files: list[str]) -> Optional[str]:
        """Try to extract trigger word from README or config"""
        # Check README for trigger word
        readme_files = [f for f in files if f.lower() in ["readme.md", "readme.txt"]]

        for readme_file in readme_files:
            try:
                readme_path = hf_hub_download(
                    repo_id, readme_file, token=settings.hf_token
                )
                with open(readme_path, "r") as f:
                    content = f.read().lower()

                # Look for common trigger word patterns
                trigger_patterns = [
                    "trigger word:",
                    "trigger:",
                    "instance prompt:",
                    "activation word:",
                ]

                for pattern in trigger_patterns:
                    if pattern in content:
                        idx = content.find(pattern)
                        # Extract word after pattern
                        remainder = content[idx + len(pattern):].strip()
                        # Get first word or quoted string
                        if remainder.startswith('"') or remainder.startswith("'"):
                            end_quote = remainder.find(remainder[0], 1)
                            if end_quote > 0:
                                return remainder[1:end_quote]
                        else:
                            words = remainder.split()
                            if words:
                                return words[0].strip("`*_")

            except Exception as e:
                logger.warning(f"Could not read {readme_file}: {e}")

        return None

    def get_lora_url(self, repo_id: str, weights_file: Optional[str] = None) -> str:
        """
        Get the direct URL for LoRA weights.
        This URL can be used directly with Replicate's inference models.
        """
        if not weights_file:
            weights_file = "pytorch_lora_weights.safetensors"

        return f"https://huggingface.co/{repo_id}/resolve/main/{weights_file}"

    async def download_weights(self, repo_id: str, weights_file: str) -> bytes:
        """
        Download LoRA weights from HuggingFace.

        Args:
            repo_id: HuggingFace repository ID
            weights_file: Name of the weights file to download

        Returns:
            Raw bytes of the weights file
        """
        try:
            file_path = hf_hub_download(
                repo_id, weights_file, token=settings.hf_token
            )
            with open(file_path, "rb") as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error downloading weights from '{repo_id}/{weights_file}': {e}")
            raise


# Singleton instance
huggingface_service = HuggingFaceService()
