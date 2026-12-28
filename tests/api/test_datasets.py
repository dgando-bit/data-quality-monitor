from app.modules.datasets.models import Dataset


def test_list_datasets(client, db_session):
    dataset = Dataset(
        filename="customers.csv",
        file_size_bytes=1024,
        row_count=100,
        column_count=5,
        storage_path="storage/datasets/customers.csv",
    )
    db_session.add(dataset)
    db_session.commit()

    response = client.get("/api/v1/datasets/")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["filename"] == "customers.csv"
    assert data[0]["row_count"] == 100
    assert data[0]["column_count"] == 5