
from sqlalchemy.orm import Session

from app.modules.dashboard.repository import DashboardRepository
from app.modules.dashboard.schemas import (
    DashboardSummaryResponse,
    RecentDatasetResponse,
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

        return DashboardSummaryResponse(
            total_datasets=total_datasets,
            total_quality_reports=total_quality_reports,
            average_quality_score=average_quality_score,
            recent_datasets=[
                RecentDatasetResponse.model_validate(dataset)
                for dataset in recent_datasets
            ],
        )
