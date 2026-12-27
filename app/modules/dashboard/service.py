
from sqlalchemy.orm import Session

from app.modules.dashboard.repository import DashboardRepository
from app.modules.dashboard.schemas import (
    DashboardSummaryResponse,
    RecentDatasetResponse,
    RecentQualityReportResponse,
)

class DashboardService:

    @staticmethod
    def get_summary(db: Session) -> DashboardSummaryResponse:
        total_datasets = DashboardRepository.count_datasets(db)

        total_quality_reports = (
            DashboardRepository.count_quality_reports(db)
        )

        average_quality_score = (
            DashboardRepository.get_average_quality_score(db)
        )

        recent_datasets = DashboardRepository.get_recent_datasets(
            db,
            limit=5,
        )

        recent_quality_reports = (
            DashboardRepository.get_recent_quality_reports(db, limit=10)
        )

        return DashboardSummaryResponse(
            total_datasets=total_datasets,
            total_quality_reports=total_quality_reports,
            average_quality_score=average_quality_score,
            recent_datasets=[
                RecentDatasetResponse.model_validate(dataset)
                for dataset in recent_datasets
            ],
            recent_quality_reports=[
                RecentQualityReportResponse(**report)
                for report in recent_quality_reports
            ],
        )
