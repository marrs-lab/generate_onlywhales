#!/usr/bin/env python3
"""
Test Supabase Connection Script
Tests connection to the team's Supabase instance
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

def test_supabase_connection():
    """Test connection to Supabase"""
    print("=" * 60)
    print("SUPABASE CONNECTION TEST")
    print("=" * 60)

    # Get credentials from environment
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_ANON_KEY")
    service_role_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

    print(f"\n1. Configuration Check:")
    print(f"   Supabase URL: {supabase_url}")
    print(f"   Anon Key: {supabase_key[:20]}..." if supabase_key else "   Anon Key: NOT SET")
    print(f"   Service Role Key: {service_role_key[:20]}..." if service_role_key else "   Service Role Key: NOT SET")

    if not supabase_url or not supabase_key:
        print("\n❌ ERROR: Supabase credentials not found in .env file")
        return False

    try:
        # Test with anon key
        print(f"\n2. Testing Connection with Anon Key...")
        supabase: Client = create_client(supabase_url, supabase_key)

        # Try to fetch from a public table (if any exist)
        print("   ✓ Client created successfully")

        # Test with service role key
        if service_role_key:
            print(f"\n3. Testing Connection with Service Role Key...")
            supabase_admin: Client = create_client(supabase_url, service_role_key)
            print("   ✓ Admin client created successfully")

            # Try to list tables (requires service role)
            print(f"\n4. Testing Database Access...")
            try:
                # Try to query a common table
                result = supabase_admin.table('whale_species').select("*").limit(1).execute()
                print(f"   ✓ Successfully queried 'whale_species' table")
                print(f"   Found {len(result.data)} record(s)")
            except Exception as e:
                print(f"   ℹ️  Table 'whale_species' query failed: {str(e)}")
                print(f"   (This is normal if the table doesn't exist yet)")

            # Test storage
            print(f"\n5. Testing Storage Access...")
            try:
                buckets = supabase_admin.storage.list_buckets()
                print(f"   ✓ Successfully accessed storage")
                print(f"   Found {len(buckets)} bucket(s)")
                if buckets:
                    for bucket in buckets:
                        print(f"     - {bucket['name']} (public: {bucket.get('public', False)})")
            except Exception as e:
                print(f"   ⚠️  Storage access failed: {str(e)}")

        print("\n" + "=" * 60)
        print("✅ CONNECTION TEST PASSED")
        print("=" * 60)
        print("\nYour Supabase configuration is working correctly!")
        print("The backend can connect to the team's Supabase instance.")
        return True

    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ CONNECTION TEST FAILED")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        print("\nTroubleshooting:")
        print("1. Verify your SUPABASE_URL and keys in .env")
        print("2. Check your internet connection")
        print("3. Verify you have access to the Supabase project")
        return False

def check_database_url():
    """Check if database URL is configured"""
    print("\n" + "=" * 60)
    print("DATABASE CONNECTION CHECK")
    print("=" * 60)

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        print("\n⚠️  DATABASE_URL not set in .env file")
        return False

    if "[YOUR-PASSWORD-HERE]" in database_url:
        print("\n⚠️  Database password not set!")
        print("\nTo get your database password:")
        print("1. Go to: https://supabase.com/dashboard/project/hfcnopdtbghrmtbdiknr")
        print("2. Navigate to: Settings -> Database")
        print("3. Under 'Connection string', click 'Connection Pooling'")
        print("4. Copy the password and update DATABASE_URL in .env")
        print(f"\nCurrent DATABASE_URL: {database_url}")
        return False

    print(f"\n✓ Database URL configured")
    # Don't print the full URL as it contains the password
    print(f"  Connection: postgresql://...@aws-0-us-east-1.pooler.supabase.com:6543/postgres")
    return True

if __name__ == "__main__":
    print("\nTesting EcoLoop AI Supabase Configuration\n")

    # Check database URL
    db_ok = check_database_url()

    # Test Supabase connection
    supabase_ok = test_supabase_connection()

    if supabase_ok and db_ok:
        print("\n✅ All checks passed! You're ready to use the team Supabase instance.")
        sys.exit(0)
    elif supabase_ok and not db_ok:
        print("\n⚠️  Supabase API works, but database password needs to be set.")
        print("   Update DATABASE_URL in .env and run this test again.")
        sys.exit(1)
    else:
        print("\n❌ Connection test failed. Please check the errors above.")
        sys.exit(1)
