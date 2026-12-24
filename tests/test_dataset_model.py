from app.modules.datasets.models import Dataset
from app.core.database import Base


def test_dataset_model_is_registered():
    assert "datasets" in Base.metadata.tables


def test_dataset_table_columns():
    columns = Dataset.__table__.columns

    assert "id" in columns
    assert "filename" in columns
    assert "file_size_bytes" in columns
    assert "row_count" in columns
    assert "column_count" in columns
    assert "created_at" in columns
    assert "storage_path" in columns