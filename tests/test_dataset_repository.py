
import uuid

from app.core.database import SessionLocal
from app.modules.datasets.models import Dataset
from app.modules.datasets.repository import DatasetRepository


def test_dataset_repository_operations():
    db = SessionLocal()
    dataset_id = uuid.uuid4()

    try:
        dataset = Dataset(
            id=dataset_id,
            filename="customers_test.csv",
            file_size_bytes=2048,
            row_count=150,
            column_count=6,
            storage_path=f"datasets/{dataset_id}.csv",
        )

        # Create
        created = DatasetRepository.create(db, dataset)

        assert created.id == dataset_id
        assert created.filename == "customers_test.csv"
        assert created.created_at is not None

        # Get by ID
        retrieved = DatasetRepository.get_by_id(db, dataset_id)

        assert retrieved is not None
        assert retrieved.id == dataset_id

        # List
        datasets = DatasetRepository.list_all(db)

        assert any(item.id == dataset_id for item in datasets)

    finally:
        db.rollback()
        db.close()
