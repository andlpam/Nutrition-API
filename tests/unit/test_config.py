import pytest
from src.core.config import get_settings
from urllib.parse import quote_plus

@pytest.fixture(scope="module")
def config_settings():
    return get_settings()

def test_edamam_config_loaded(config_settings):
    """Test that Edamam configuration settings are loaded correctly"""
    assert config_settings.EDAMAM_API_KEY is not None
    assert config_settings.EDAMAM_API_ID is not None
    assert config_settings.EDAMAM_API_URL is not None
    print(f"EDAMAM_API_URL: {config_settings.EDAMAM_API_URL}")
    print(f"EDAMAM_API_ID: {config_settings.EDAMAM_API_ID}")
    print(f"EDAMAM_API_KEY: {config_settings.EDAMAM_API_KEY}")

def test_fat_secret_config_loaded(config_settings):
    """Test that FatSecret configuration settings are loaded correctly"""
    assert config_settings.FAT_SECRET_CLIENT_KEY is not None
    assert config_settings.FAT_SECRET_CLIENT_ID_KEY is not None
    assert config_settings.FAT_SECRET_API_URL is not None


def test_database_url_construction(config_settings):
    """Test that the DATABASE_URL is constructed correctly"""
    assert config_settings.DATABASE_URL is not None
    assert config_settings.DATABASE_URL.startswith("postgresql+psycopg2://")
    assert config_settings.POSTGRES_PASSWORD is not None
    assert config_settings.POSTGRES_DB is not None
    assert config_settings.POSTGRES_SERVER is not None
    assert config_settings.POSTGRES_USER is not None
    assert config_settings.CONNECTION_DEFS is not None
    
    try:
        encoded_password = quote_plus(config_settings.POSTGRES_PASSWORD)
        assert encoded_password in config_settings.DATABASE_URL
    except Exception as e:
        print(f"Error encoding password: {e}")
    assert config_settings.POSTGRES_DB in config_settings.DATABASE_URL
    assert config_settings.POSTGRES_SERVER in config_settings.DATABASE_URL
    assert config_settings.POSTGRES_USER in config_settings.DATABASE_URL
    print(f"DATABASE_URL: {config_settings.DATABASE_URL}")
    