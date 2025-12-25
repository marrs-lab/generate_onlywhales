#!/usr/bin/env python3
"""Test script to verify Replicate deployment API works"""

import replicate
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API token
api_token = os.getenv("REPLICATE_API_TOKEN")
if not api_token:
    print("ERROR: REPLICATE_API_TOKEN not found in environment")
    exit(1)

print(f"Using API token: {api_token[:10]}...")

# Create client
client = replicate.Client(api_token=api_token)

# Test deployment
deployment_name = "aryamandalal/whale-lora"
print(f"\nTesting deployment: {deployment_name}")

try:
    # Get the deployment
    deployment = client.deployments.get(deployment_name)
    print(f"✅ Successfully got deployment: {deployment}")

    # Create a prediction
    print("\nCreating prediction...")
    prediction = deployment.predictions.create(
        input={
            "prompt": "drone view of a humpback whale swimming in the arctic ocean [top-down]",
            "num_outputs": 1,
            "width": 1024,
            "height": 1024,
            "num_inference_steps": 50,
            "guidance_scale": 7.5,
        }
    )

    print(f"✅ Prediction created with ID: {prediction.id}")
    print(f"Status: {prediction.status}")

    # Wait for completion
    print("Waiting for prediction to complete...")
    prediction.wait()

    print(f"✅ Prediction completed!")
    print(f"Status: {prediction.status}")
    print(f"Output: {prediction.output}")

    if prediction.output:
        print(f"\n✅ SUCCESS! Generated image URL: {prediction.output[0]}")
    else:
        print("\n❌ ERROR: No output from prediction")

except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
