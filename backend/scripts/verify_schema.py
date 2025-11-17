#!/usr/bin/env python3
"""
Verify Supabase Schema Script
Checks if all required tables and buckets exist
"""
import os
import sys
from pathlib import Path

# Add the backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def verify_schema():
    """Verify database schema"""
    print("=" * 60)
    print("DATABASE SCHEMA VERIFICATION")
    print("=" * 60)

    supabase_url = os.getenv("SUPABASE_URL")
    service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

    if not supabase_url or not service_role_key:
        print("❌ ERROR: Supabase credentials not found")
        return False

    try:
        supabase: Client = create_client(supabase_url, service_role_key)

        # Expected tables
        expected_tables = [
            "whale_species",
            "images",
            "contact_messages",
            "uploaded_images"
        ]

        print("\n1. Checking Tables:")
        all_tables_exist = True

        for table in expected_tables:
            try:
                result = supabase.table(table).select("*").limit(1).execute()
                record_count = supabase.table(table).select("*", count="exact").execute()
                count = record_count.count if hasattr(record_count, 'count') else 'unknown'
                print(f"   ✓ {table:20} - EXISTS (records: {count})")
            except Exception as e:
                print(f"   ✗ {table:20} - MISSING or ERROR: {str(e)}")
                all_tables_exist = False

        # Check storage buckets
        print("\n2. Checking Storage Buckets:")
        expected_buckets = ["whale-images"]

        try:
            buckets = supabase.storage.list_buckets()
            bucket_names = [b.name if hasattr(b, 'name') else str(b) for b in buckets]

            for bucket_name in expected_buckets:
                if bucket_name in bucket_names or any(bucket_name in str(b) for b in buckets):
                    print(f"   ✓ {bucket_name:20} - EXISTS")
                else:
                    print(f"   ✗ {bucket_name:20} - MISSING")
                    all_tables_exist = False

            # List all buckets
            print(f"\n   All buckets found: {len(buckets)}")
            for bucket in buckets:
                bucket_info = str(bucket) if not hasattr(bucket, 'name') else bucket.name
                print(f"     - {bucket_info}")

        except Exception as e:
            print(f"   ⚠️  Could not check storage buckets: {str(e)}")

        # Check sample data
        print("\n3. Sample Data:")
        try:
            whale_data = supabase.table("whale_species").select("*").limit(3).execute()
            if whale_data.data:
                print(f"   ✓ Found {len(whale_data.data)} whale species (showing first 3):")
                for species in whale_data.data[:3]:
                    print(f"     - {species.get('common_name', 'Unknown')} ({species.get('scientific_name', 'Unknown')})")
            else:
                print("   ⚠️  No whale species data found")
        except Exception as e:
            print(f"   ⚠️  Could not fetch whale species: {str(e)}")

        print("\n" + "=" * 60)
        if all_tables_exist:
            print("✅ SCHEMA VERIFICATION PASSED")
            print("=" * 60)
            print("\nAll required tables and buckets exist!")
            print("Your team's Supabase instance is properly configured.")
            return True
        else:
            print("⚠️  SCHEMA VERIFICATION INCOMPLETE")
            print("=" * 60)
            print("\nSome tables or buckets are missing.")
            print("You may need to run migrations or ask your team about setup.")
            return False

    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ SCHEMA VERIFICATION FAILED")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        return False

if __name__ == "__main__":
    success = verify_schema()
    sys.exit(0 if success else 1)
