
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict



class RecentQualityReportResponse(BaseModel):
    id: UUID
    dataset_id: UUID
    dataset_filename: str
    quality_score: float
    created_at: datetime

class DashboardSummaryResponse(BaseModel):
    total_datasets: int
    total_quality_reports: int
    average_quality_score: float | None
    recent_datasets: list["RecentDatasetResponse"]
    recent_quality_reports: list[RecentQualityReportResponse]


class RecentDatasetResponse(BaseModel):
    id: UUID
    filename: str
    row_count: int | None
    column_count: int | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
