
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base
from app.modules.datasets.models import Dataset
from app.modules.profiling.models import DatasetProfile
from app.modules.quality.models import QualityReport
from fastapi.testclient import TestClient

from app.main import app
from app.core.database import get_db

# TEST_DATABASE_URL = (
#     "postgresql+psycopg://quality_user:"
#     "TON_MOT_DE_PASSE@localhost:5432/quality_monitor_test"
# )
from app.core.config import settings

TEST_DATABASE_URL = settings.database_url.set(
    database="quality_monitor_test"
)

@pytest.fixture(scope="session")
def test_engine():
    engine = create_engine(TEST_DATABASE_URL)

    Base.metadata.create_all(bind=engine)

    yield engine

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture
def db_session(test_engine):
    connection = test_engine.connect()
    transaction = connection.begin()

    TestingSessionLocal = sessionmaker(
        bind=connection,
        autoflush=False,
        autocommit=False,
        join_transaction_mode="create_savepoint",
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        transaction.rollback()
        connection.close()

@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()