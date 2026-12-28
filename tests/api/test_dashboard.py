from app.modules.datasets.models import Dataset
from app.modules.quality.models import QualityReport


def test_dashboard_summary(client):
    response = client.get("/api/v1/dashboard/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_datasets"] == 0
    assert data["total_quality_reports"] == 0
    assert data["average_quality_score"] is None
    assert data["recent_datasets"] == []
    assert data["recent_quality_reports"] == []


def test_dashboard_summary_with_data(client, db_session):
    dataset = Dataset(
        filename="customers.csv",
        file_size_bytes=1024,
        row_count=100,
        column_count=5,
        storage_path="storage/datasets/customers.csv",
    )
    db_session.add(dataset)
    db_session.flush()

    report = QualityReport(
        dataset_id=dataset.id,
        quality_score=85.5,
        report_data={},
    )
    db_session.add(report)
    db_session.commit()

    response = client.get("/api/v1/dashboard/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_datasets"] == 1
    assert data["total_quality_reports"] == 1
    assert data["average_quality_score"] == 85.5
    assert len(data["recent_datasets"]) == 1
    assert len(data["recent_quality_reports"]) == 1
    assert data["recent_quality_reports"][0]["dataset_filename"] == "customers.csv"