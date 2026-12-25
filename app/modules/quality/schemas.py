
from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class QualityReportResponse(BaseModel):
    id: UUID
    dataset_id: UUID
    quality_score: float
    report_data: dict[str, Any]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class QualityReportListResponse(BaseModel):
    items: list[QualityReportResponse]
    total: int
    offset: int
    limit: int
