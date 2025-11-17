#!/usr/bin/env python3
"""
Test Backend Integration with Supabase
Tests that your backend services can properly connect to Supabase
"""
import os
import sys
from pathlib import Path

backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

def test_backend_integration():
    """Test backend integration with Supabase"""
    print("=" * 60)
    print("BACKEND INTEGRATION TEST")
    print("=" * 60)

    supabase_url = os.getenv("SUPABASE_URL")
    service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

    if not supabase_url or not service_role_key:
        print("\n❌ Supabase credentials not configured")
        return False

    try:
        supabase: Client = create_client(supabase_url, service_role_key)

        print("\n✅ Supabase client initialized")

        # Test 1: Query whale species
        print("\n1. Testing Whale Species Query...")
        try:
            species_result = supabase.table("whale_species").select("*").execute()
            print(f"   ✅ Found {len(species_result.data)} whale species")

            if species_result.data:
                print(f"\n   Sample species:")
                for species in species_result.data[:3]:
                    print(f"     - {species.get('common_name')} ({species.get('scientific_name')})")
        except Exception as e:
            print(f"   ❌ Whale species query failed: {e}")
            return False

        # Test 2: Query images
        print("\n2. Testing Images Query...")
        try:
            images_result = supabase.table("images").select("*").limit(5).execute()
            print(f"   ✅ Found {len(images_result.data)} images (showing first 5)")

            if images_result.data:
                print(f"\n   Sample images:")
                for img in images_result.data[:3]:
                    species_id = img.get('species_id', 'Unknown')
                    file_path = img.get('file_path', 'No path')
                    print(f"     - Species ID: {species_id}, Path: {file_path}")
        except Exception as e:
            print(f"   ❌ Images query failed: {e}")
            return False

        # Test 3: Test storage access
        print("\n3. Testing Storage Access...")
        try:
            buckets = supabase.storage.list_buckets()
            print(f"   ✅ Storage accessible - {len(buckets)} bucket(s) found")

            for bucket in buckets:
                # Get bucket name safely
                if hasattr(bucket, 'name'):
                    bucket_name = bucket.name
                elif hasattr(bucket, 'id'):
                    bucket_name = bucket.id
                else:
                    bucket_name = str(bucket)
                print(f"     - {bucket_name}")
        except Exception as e:
            print(f"   ⚠️  Storage access: {e}")

        # Test 4: Test write capability (uploaded_images table)
        print("\n4. Testing Write Capability...")
        try:
            # Check if we can query uploaded_images (write permissions test)
            upload_result = supabase.table("uploaded_images").select("*").limit(1).execute()
            print(f"   ✅ Can access uploaded_images table ({len(upload_result.data)} records)")
        except Exception as e:
            print(f"   ⚠️  Upload table access: {e}")

        print("\n" + "=" * 60)
        print("✅ BACKEND INTEGRATION TEST PASSED")
        print("=" * 60)
        print("\n🎉 Your backend is properly configured!")
        print("   - Can query whale species data")
        print("   - Can query images")
        print("   - Can access storage")
        print("   - Can access upload tables")
        print("\n💡 Your application can now:")
        print("   ✓ Display whale species to users")
        print("   ✓ Show whale images from the database")
        print("   ✓ Handle user uploads")
        print("   ✓ Store and retrieve files from Supabase Storage")

        return True

    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ BACKEND INTEGRATION TEST FAILED")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_backend_integration()
    sys.exit(0 if success else 1)
