from app.core.settings import settings


def test_settings_loading():
    """Test that settings load correctly from .env.test file"""
    assert settings.project_name == "ecoLoop"
    assert settings.environment == "development"
    assert settings.debug is True
    assert settings.database_url is not None
    assert settings.supabase_url is not None
    assert settings.supabase_anon_key is not None
    assert settings.supabase_service_role_key is not None


def test_database_settings():
    """Test that database settings are loaded"""
    assert settings.database_url.startswith("postgresql://")
    assert "127.0.0.1:54322" in settings.database_url


def test_s3_storage_settings():
    """Test that S3 storage settings are loaded"""
    assert settings.s3_access_key is not None
    assert settings.s3_secret_key is not None
    assert settings.s3_region == "local"
    assert settings.s3_endpoint == "http://127.0.0.1:54321/storage/v1/s3"


def test_optional_settings():
    """Test optional settings"""
    assert settings.hf_token is not None  # Should be loaded from .env.test


def test_api_settings():
    """Test API configuration settings"""
    assert settings.api_v1_prefix == "/api/v1"
    assert isinstance(settings.allowed_origins, list)
    assert "http://localhost:3000" in settings.allowed_origins
