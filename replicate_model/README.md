# Whale LORA Model Deployment to Replicate

This directory contains the configuration to deploy the drone-humpback-whale-lora model to Replicate.

## Prerequisites

1. Docker running (✓ Already installed)
2. Cog installed (✓ Already installed)
3. Replicate account with CLI auth token

## Deployment Steps

### 1. Get your Replicate CLI Auth Token

Visit [https://replicate.com/auth/token](https://replicate.com/auth/token) and copy your CLI auth token.

### 2. Login to Replicate with Cog

```bash
cd /Users/aryamandalal/Desktop/EcoLoopAI/GitLab_EcoLoopAI/app_whales/replicate_model
cog login
```

When prompted, paste your CLI auth token.

### 3. Push the Model to Replicate

Replace `YOUR_USERNAME` with your Replicate username:

```bash
cog push r8.im/YOUR_USERNAME/whale-lora
```

This will:
- Build a Docker container with SDXL + LORA weights
- Download the henrysun9074/drone-humpback-whale-lora-1 model from HuggingFace
- Push everything to Replicate
- Make the model available for inference

**Note:** The build process may take 10-20 minutes as it downloads large model files.

### 4. Update Backend Configuration

After the push completes, you'll receive a model URL like:
```
r8.im/YOUR_USERNAME/whale-lora:VERSION_HASH
```

Update the backend code at:
```
GitLab_EcoLoopAI/app_whales/backend/app/services/host_model_service.py
```

Change line 139 from:
```python
"stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b"
```

To:
```python
"YOUR_USERNAME/whale-lora:VERSION_HASH"
```

Or use the backend update that's already been prepared (see below).

## Model Details

**Base Model:** Stability AI SDXL
**LORA Model:** henrysun9074/drone-humpback-whale-lora-1
**Purpose:** Generate high-quality drone-perspective images of humpback whales

## Inference Parameters

The model accepts:
- `prompt` (str): Text description of the whale image
- `negative_prompt` (str): What to avoid in the image
- `width` (int): Output width (default: 1024)
- `height` (int): Output height (default: 1024)
- `num_inference_steps` (int): Number of denoising steps (default: 50)
- `guidance_scale` (float): CFG scale (default: 7.5)
- `num_outputs` (int): Number of images to generate (default: 1)
- `seed` (int, optional): Random seed for reproducibility

## Testing Locally (Optional)

Before pushing, you can test the model locally:

```bash
cog predict -i prompt="a humpback whale breaching in the ocean"
```

## Troubleshooting

If the build fails:
1. Ensure Docker has enough resources (at least 8GB RAM, 20GB disk space)
2. Check Docker is running: `docker ps`
3. Try building first: `cog build`
4. Check Cog logs for specific errors

## Cost Considerations

- Building: Free (runs locally)
- Pushing: Free
- Running predictions: Charged based on GPU time (typically $0.00055/sec on T4)
- First prediction: ~60s (cold start)
- Subsequent predictions: ~20-30s

## Alternative: Using Existing Replicate Models

If you prefer not to deploy your own model, you can also use the base SDXL model with prompt engineering to generate whale images (current implementation).
