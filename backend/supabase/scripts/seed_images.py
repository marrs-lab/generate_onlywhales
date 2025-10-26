#!/usr/bin/env python3
"""
Claude generated and modified
Seed script for images data populates the images table with initial data from images.json
"""

import asyncio
import json
import sys
from pathlib import Path
import uuid

# Add the backend directory to Python path so we can import from app
sys.path.append(str(Path(__file__).parent.parent))

from app.db.session import supabase
from app.db.supabase.sb_images_repo import SupabaseImagesRepository

# Import from models __init__.py to avoid circular import issues
from app.models import Images, ImagesInsert, PublicImageStatusEnum


async def load_images_data():
    """Load images data from JSON file."""
    data_file = Path(__file__).parent.parent / "data" / "images.json"

    try:
        with open(data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Could not find {data_file}")
        sys.exit(1)


def map_status_to_enum(status_str: str) -> PublicImageStatusEnum:
    """Map string status to enum."""
    status_mapping = {
        "pending_clip": PublicImageStatusEnum.PENDING_CLIP,
        "clip_passed": PublicImageStatusEnum.CLIP_PASSED,
        "clip_failed": PublicImageStatusEnum.CLIP_FAILED,
        "in_rating": PublicImageStatusEnum.IN_RATING,
        "approved": PublicImageStatusEnum.APPROVED,
        "rejected": PublicImageStatusEnum.REJECTED,
    }

    return status_mapping.get(status_str, PublicImageStatusEnum.PENDING_CLIP)


async def seed_images():
    """Seed the images table with data from images.json."""
    print("Starting images seeding...")

    # Load JSON data
    images_data = await load_images_data()

    # Repo
    images_repo = SupabaseImagesRepository()

    total_images = len(images_data)
    successful_inserts = 0
    failed_inserts = 0

    for idx, image in enumerate(images_data, 1):
        # Convert species_id from string to int if needed
        species_id = None
        if image.get("species_id"):
            try:
                species_id = int(image["species_id"])
            except (ValueError, TypeError):
                print(
                    f"⚠️  Invalid species_id for image {idx}: {image.get('species_id')}"
                )
                species_id = None
        # Convert user_id string to UUID if needed
        user_id = uuid.UUID(image["user_id"])

        # Map status string to enum
        status = map_status_to_enum(image.get("status", "pending_clip"))

        # Create ImagesInsert object
        image_insert = ImagesInsert(
            file_path=image["file_path"],
            image_type=image["image_type"],
            user_id=user_id,
            species_id=species_id,
            status=status,
        )

        response = await images_repo.insert(image_insert)

        if isinstance(response, Images):
            print(
                f"✅ [{idx}/{total_images}] Successfully inserted image: {image['file_path'][:50]}..."
            )
            successful_inserts += 1
        else:
            print(
                f"❌ [{idx}/{total_images}] Failed to insert image: {image['file_path'][:50]}..."
            )
            failed_inserts += 1

    return successful_inserts, failed_inserts


if __name__ == "__main__":
    successful, failed = asyncio.run(seed_images())
    if failed == 0:
        print("All images were successfully seeded!")
        sys.exit(0)
    else:
        print(f"{failed} images failed to be inserted. Check the errors above.")
        sys.exit(1)
