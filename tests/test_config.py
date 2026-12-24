
from app.core.config import settings


def test_settings_are_loaded():
    assert settings.app_name == "Data Quality Monitor API"
    assert settings.db_host == "localhost"
    assert settings.db_port == 5432
    assert settings.db_name == "quality_monitor"
    assert settings.db_user == "quality_user"


def test_database_url_is_created():
    url = settings.database_url

    assert url.drivername == "postgresql+psycopg"
    assert url.host == "localhost"
    assert url.port == 5432
    assert url.database == "quality_monitor"
