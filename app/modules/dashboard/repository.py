
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.modules.datasets.models import Dataset
from app.modules.quality.models import QualityReport


class DashboardRepository:

    @staticmethod
    def count_datasets(db: Session) -> int:
        statement = select(func.count()).select_from(Dataset)
        return db.scalar(statement) or 0

    @staticmethod
    def count_quality_reports(db: Session) -> int:
        statement = select(func.count()).select_from(QualityReport)
        return db.scalar(statement) or 0

    @staticmethod
    def get_average_quality_score(db: Session) -> float | None:
        statement = select(func.avg(QualityReport.quality_score))
        result = db.scalar(statement)

        return round(float(result), 2) if result is not None else None

    @staticmethod
    def get_recent_datasets(
        db: Session,
        limit: int = 5,
    ) -> list[Dataset]:
        statement = (
            select(Dataset)
            .order_by(Dataset.created_at.desc())
            .limit(limit)
        )

        return list(db.scalars(statement).all())

    @staticmethod
    def get_recent_quality_reports(db: Session, limit: int = 10):
        statement = (
            select(
                QualityReport.id,
                QualityReport.dataset_id,
                Dataset.filename.label("dataset_filename"),
                QualityReport.quality_score,
                QualityReport.created_at,
            )
            .join(Dataset, QualityReport.dataset_id == Dataset.id)
            .order_by(QualityReport.created_at.desc())
            .limit(limit)
        )

        return db.execute(statement).mappings().all()
