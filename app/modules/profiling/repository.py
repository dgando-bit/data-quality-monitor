
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.profiling.models import DatasetProfile


class ProfilingRepository:

    @staticmethod
    def create(
        db: Session,
        profile: DatasetProfile
    ) -> DatasetProfile:
        db.add(profile)
        db.flush()
        db.refresh(profile)
        return profile

    @staticmethod
    def get_by_dataset_id(
        db: Session,
        dataset_id: UUID
    ) -> DatasetProfile | None:
        statement = select(DatasetProfile).where(
            DatasetProfile.dataset_id == dataset_id
        )
        return db.scalar(statement)
