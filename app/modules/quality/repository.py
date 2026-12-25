from uuid import UUID

from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.modules.quality.models import QualityReport


class QualityRepository:
	@staticmethod
	def create(db: Session, report: QualityReport) -> QualityReport:
		db.add(report)
		db.flush()
		db.refresh(report)
		return report

	@staticmethod
	def get_by_id(db: Session, report_id: UUID) -> QualityReport | None:
		return db.get(QualityReport, report_id)

	@staticmethod
	def list_by_dataset_id(
			db: Session,
			dataset_id: UUID,
	        offset: int = 0,
			limit: int = 20) -> list[QualityReport]:
		statement = (
			select(QualityReport)
			.where(QualityReport.dataset_id == dataset_id)
			.order_by(QualityReport.created_at.desc())
			.offset(offset)
			.limit(limit)
		)
		return list(db.scalars(statement).all())

	@staticmethod
	def count_by_dataset_id(db: Session, dataset_id: UUID) -> int:
		statement = select(func.count()).select_from(QualityReport).where(
			QualityReport.dataset_id == dataset_id
		)
		return db.scalar(statement) or 0
