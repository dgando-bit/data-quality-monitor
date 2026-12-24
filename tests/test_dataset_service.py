
import uuid

import pytest

from app.core.database import SessionLocal

from app.modules.datasets.models import Dataset
from app.modules.datasets.exceptions import DatasetNotFoundError
from app.modules.datasets.service import DatasetService

def test_dataset_service_operations():
    db = SessionLocal()
    dataset = None

    try:
        # Create
        dataset = DatasetService.create_dataset(
            db,
            filename="sales_test.csv",
            file_size_bytes=4096,
            storage_path="storage/datasets/sales_test.csv",
            row_count=200,
            column_count=8,
        )

        assert dataset.id is not None
        assert dataset.filename == "sales_test.csv"
        assert dataset.created_at is not None

        # Get by ID
        retrieved = DatasetService.get_dataset(db, dataset.id)

        assert retrieved.id == dataset.id

        # List
        datasets = DatasetService.list_datasets(db)

        assert any(item.id == dataset.id for item in datasets)

    finally:
        # The service commits, so we explicitly clean up test data.
        if dataset is not None:
            db.delete(dataset)
            db.commit()

        db.close()


def test_dataset_service_raises_when_not_found():
    db = SessionLocal()

    try:
        unknown_id = uuid.uuid4()

        with pytest.raises(DatasetNotFoundError):
            DatasetService.get_dataset(db, unknown_id)

    finally:
        db.close()
