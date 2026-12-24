
import uuid
from datetime import datetime, timezone

from app.modules.datasets.models import Dataset
from app.modules.datasets.schemas import DatasetResponse


def test_dataset_response_from_orm():
    dataset_id = uuid.uuid4()
    dataset = Dataset(
        id=dataset_id,
        filename="customers.csv",
        file_size_bytes=1024,
        row_count=100,
        column_count=5,
        created_at=datetime.now(timezone.utc),
        storage_path=f"datasets/{dataset_id}.csv",
    )

    response = DatasetResponse.model_validate(dataset)

    assert response.filename == "customers.csv"
    assert response.file_size_bytes == 1024
    assert response.row_count == 100
    assert response.column_count == 5
    assert isinstance(response.id, uuid.UUID)
    assert isinstance(response.created_at, datetime)
    assert response.storage_path == f"datasets/{dataset_id}.csv"
