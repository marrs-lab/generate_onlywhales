"""
Cog predictor for SDXL with Humpback Whale LORA
Model: henrysun9074/drone-humpback-whale-lora-1
"""

import os
from typing import List
import torch
from diffusers import StableDiffusionXLPipeline, AutoencoderKL
from huggingface_hub import hf_hub_download
from cog import BasePredictor, Input, Path


MODEL_CACHE = "model-cache"
SDXL_MODEL_ID = "stabilityai/stable-diffusion-xl-base-1.0"
LORA_REPO_ID = "henrysun9074/drone-humpback-whale-lora-1"


class Predictor(BasePredictor):
    def setup(self) -> None:
        """Load the model into memory to make running multiple predictions efficient"""

        print("Loading SDXL base model...")

        # Load SDXL pipeline
        self.pipe = StableDiffusionXLPipeline.from_pretrained(
            SDXL_MODEL_ID,
            torch_dtype=torch.float16,
            variant="fp16",
            use_safetensors=True,
            cache_dir=MODEL_CACHE,
        )

        # Move to GPU
        self.pipe.to("cuda")

        print("Loading LORA weights...")

        # Download and load LORA weights
        try:
            # Try to download the LORA weights
            lora_path = hf_hub_download(
                repo_id=LORA_REPO_ID,
                filename="pytorch_lora_weights.safetensors",
                cache_dir=MODEL_CACHE,
            )

            # Load LORA weights into the pipeline
            self.pipe.load_lora_weights(lora_path)
            print(f"Successfully loaded LORA weights from {lora_path}")

        except Exception as e:
            print(f"Error loading LORA weights: {e}")
            print("Attempting alternative LORA file names...")

            # Try alternative filenames
            for filename in ["adapter_model.safetensors", "lora_weights.safetensors"]:
                try:
                    lora_path = hf_hub_download(
                        repo_id=LORA_REPO_ID,
                        filename=filename,
                        cache_dir=MODEL_CACHE,
                    )
                    self.pipe.load_lora_weights(lora_path)
                    print(f"Successfully loaded LORA weights from {filename}")
                    break
                except Exception as inner_e:
                    print(f"Failed to load {filename}: {inner_e}")
                    continue

        # Enable memory optimizations
        self.pipe.enable_model_cpu_offload()
        self.pipe.enable_vae_slicing()

        print("Model setup complete!")

    def predict(
        self,
        prompt: str = Input(
            description="Text prompt for image generation",
            default="a humpback whale breaching in the ocean",
        ),
        negative_prompt: str = Input(
            description="Negative prompt to guide what not to generate",
            default="low quality, blurry, distorted, artificial",
        ),
        width: int = Input(
            description="Width of output image",
            default=1024,
            ge=256,
            le=2048,
        ),
        height: int = Input(
            description="Height of output image",
            default=1024,
            ge=256,
            le=2048,
        ),
        num_inference_steps: int = Input(
            description="Number of denoising steps",
            default=50,
            ge=1,
            le=100,
        ),
        guidance_scale: float = Input(
            description="Scale for classifier-free guidance",
            default=7.5,
            ge=1.0,
            le=20.0,
        ),
        num_outputs: int = Input(
            description="Number of images to generate",
            default=1,
            ge=1,
            le=4,
        ),
        seed: int = Input(
            description="Random seed. Leave blank to randomize the seed",
            default=None,
        ),
    ) -> List[Path]:
        """Run a single prediction on the model"""

        if seed is None:
            seed = int.from_bytes(os.urandom(2), "big")

        print(f"Using seed: {seed}")
        generator = torch.Generator("cuda").manual_seed(seed)

        output_paths = []

        for i in range(num_outputs):
            print(f"Generating image {i + 1}/{num_outputs}...")

            # Generate image
            image = self.pipe(
                prompt=prompt,
                negative_prompt=negative_prompt,
                width=width,
                height=height,
                num_inference_steps=num_inference_steps,
                guidance_scale=guidance_scale,
                generator=generator,
            ).images[0]

            # Save image
            output_path = f"/tmp/output_{i}.png"
            image.save(output_path)
            output_paths.append(Path(output_path))

            print(f"Saved image to {output_path}")

        return output_paths
