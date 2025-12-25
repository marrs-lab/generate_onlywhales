#!/usr/bin/env python3
"""
Test Direct Database Connection
Tests PostgreSQL connection using DATABASE_URL
"""
import os
import sys
from pathlib import Path

backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_database_connection():
    """Test direct PostgreSQL connection"""
    print("=" * 60)
    print("DIRECT DATABASE CONNECTION TEST")
    print("=" * 60)

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        print("\n❌ DATABASE_URL not configured")
        return False

    try:
        # Try importing psycopg2 or asyncpg
        try:
            import psycopg2
            driver = "psycopg2"
        except ImportError:
            try:
                import asyncpg
                driver = "asyncpg"
            except ImportError:
                print("\n⚠️  No PostgreSQL driver installed")
                print("   Installing psycopg2-binary...")
                import subprocess
                subprocess.run([sys.executable, "-m", "pip", "install", "psycopg2-binary"],
                             capture_output=True)
                import psycopg2
                driver = "psycopg2"

        print(f"\n1. Using driver: {driver}")
        print(f"2. Connecting to database...")

        if driver == "psycopg2":
            conn = psycopg2.connect(database_url)
            cursor = conn.cursor()

            # Test query
            cursor.execute("SELECT current_database(), current_user, version();")
            db_name, user, version = cursor.fetchone()

            print(f"\n✅ Connection successful!")
            print(f"   Database: {db_name}")
            print(f"   User: {user}")
            print(f"   PostgreSQL: {version.split(',')[0]}")

            # Test table access
            cursor.execute("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name;
            """)
            tables = cursor.fetchall()

            print(f"\n3. Tables in database ({len(tables)}):")
            for table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {table[0]};")
                count = cursor.fetchone()[0]
                print(f"   - {table[0]:25} ({count} records)")

            cursor.close()
            conn.close()

        print("\n" + "=" * 60)
        print("✅ DATABASE CONNECTION TEST PASSED")
        print("=" * 60)
        return True

    except Exception as e:
        print("\n" + "=" * 60)
        print("❌ DATABASE CONNECTION TEST FAILED")
        print("=" * 60)
        print(f"\nError: {str(e)}")
        print("\nPossible issues:")
        print("1. Incorrect password in DATABASE_URL")
        print("2. Network/firewall blocking connection")
        print("3. Database not accessible from your IP")
        return False

if __name__ == "__main__":
    success = test_database_connection()
    sys.exit(0 if success else 1)
