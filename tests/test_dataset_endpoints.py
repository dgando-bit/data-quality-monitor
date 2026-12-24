
import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.database import engine
from app.core.database import get_db
from app.main import app
from app.modules.datasets.models import Dataset

client = TestClient(app)


@pytest.fixture
def db_session():
    connection = engine.connect()
    transaction = connection.begin()

    db = Session(
        bind=connection,
        join_transaction_mode="create_savepoint",
    )

    try:
        yield db
    finally:
        db.close()
        transaction.rollback()
        connection.close()

@pytest.fixture
def client_with_db(db_session: Session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    yield client

    app.dependency_overrides.clear()


# Test the list datasets endpoint
def test_list_datasets(client_with_db):
    response = client_with_db.get("/api/v1/datasets/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

# Test the get dataset endpoint
def test_get_dataset(client_with_db, db_session):
    dataset_id = uuid.uuid4()
    dataset = Dataset(
        filename="integration_test.csv",
        file_size_bytes=2048,
        row_count=100,
        column_count=5,
        storage_path=f"storage/datasets/{dataset_id}.csv",
    )

    db_session.add(dataset)
    db_session.commit()
    db_session.refresh(dataset)

    response = client_with_db.get(
        f"/api/v1/datasets/{dataset.id}"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == str(dataset.id)
    assert data["filename"] == "integration_test.csv"
    assert data["file_size_bytes"] == 2048
    assert data["row_count"] == 100
    assert data["column_count"] == 5

# Test the get dataset endpoint for a non-existent dataset
def test_get_dataset_not_found(client_with_db):
    unknown_id = uuid.uuid4()

    response = client_with_db.get(
        f"/api/v1/datasets/{unknown_id}"
    )

    assert response.status_code == 404

    data = response.json()

    assert "detail" in data
    assert str(unknown_id) in data["detail"]

# Test the list datasets endpoint with pagination
def test_list_datasets_pagination(client_with_db, db_session):
    datasets = [
        Dataset(
            filename=f"pagination_test_{i}.csv",
            file_size_bytes=1024,
            row_count=100,
            column_count=5,
            storage_path=f"storage/datasets/pagination_test_{i}.csv",
        )
        for i in range(3)
    ]

    db_session.add_all(datasets)
    db_session.commit()

    response = client_with_db.get(
        "/api/v1/datasets/?offset=0&limit=2"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2


