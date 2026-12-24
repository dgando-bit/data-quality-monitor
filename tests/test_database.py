
from app.core.database import Base, SessionLocal, engine


def test_engine_configuration():
    assert engine.url.drivername == "postgresql+psycopg"
    assert engine.url.host == "localhost"
    assert engine.url.database == "quality_monitor"


def test_session_factory_configuration():
    assert SessionLocal.kw["autoflush"] is False
    assert SessionLocal.kw["autocommit"] is False


def test_declarative_base_exists():
    assert Base is not None
