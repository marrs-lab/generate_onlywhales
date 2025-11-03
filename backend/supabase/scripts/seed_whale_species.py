#!/usr/bin/env python3
"""
Claude generated and modified
Seed script for whale species data.
This script populates the whale_species table with initial data from whale_species.json.
"""

import asyncio
import json
import sys
from pathlib import Path

# Add the backend directory to Python path so we can import from app
backend_dir = Path(__file__).parent.parent.parent
sys.path.insert(0, str(backend_dir))

# Import from models __init__.py to avoid circular import issues
from app.models import WhaleSpecies, WhaleSpeciesInsert
from app.db.supabase.sb_whale_species_repo import SupabaseWhaleSpeciesRepository


async def load_whale_species_data():
    """Load whale species data from JSON file."""
    data_file = Path(Path(__file__).parent.parent, "data", "whale_species.json")

    try:
        with open(data_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Could not find {data_file}")
        sys.exit(1)


async def seed_whale_species():
    """Seed the whale_species table with data from whale_species.json."""
    print("Starting whale species seeding...")

    # Load JSON data
    species_data = await load_whale_species_data()

    # Repo
    whale_species_repo = SupabaseWhaleSpeciesRepository()

    total_species = len(species_data)
    successful_inserts = 0
    failed_inserts = 0

    for idx, species in enumerate(species_data, 1):
        # Create WhaleSpeciesInsert object
        whale_species_insert = WhaleSpeciesInsert(
            common_name=species["common_name"],
            scientific_name=species["scientific_name"],
            family=species.get("family"),
            genus=species.get("genus"),
            description=species.get("description"),
            characteristics=species.get("characteristics"),
        )
        try:
            await whale_species_repo.delete(species["id"])
        except Exception as e:
            pass
        response = await whale_species_repo.insert(whale_species_insert)

        if isinstance(response, WhaleSpecies):
            print(
                f"[{idx}/{total_species}] Successfully inserted: {species['common_name']} ({species['scientific_name']})"
            )
            successful_inserts += 1
        else:
            print(
                f"❌ [{idx}/{total_species}] Failed to insert: {species['common_name']} ({species['scientific_name']})"
            )
            failed_inserts += 1

    return successful_inserts, failed_inserts


if __name__ == "__main__":
    successful, failed = asyncio.run(seed_whale_species())
    if failed == 0:
        print("All whale species were successfully seeded!")
        sys.exit(0)
    else:
        print(f"{failed} whale species failed to be inserted. Check the errors above.")
        sys.exit(1)
