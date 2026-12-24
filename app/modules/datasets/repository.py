from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.datasets.models import Dataset


class DatasetRepository:

	@staticmethod
	def create(db: Session, dataset: Dataset) -> Dataset:
		db.add(dataset)
		db.flush()
		db.refresh(dataset)

		return dataset

	@staticmethod
	def get_by_id(db: Session, dataset_id: UUID) -> Dataset | None:
		return db.get(Dataset, dataset_id)

	@staticmethod
	def list_all(
			db: Session,
			offset: int = 0,
			limit: int = 20,
	) -> list[Dataset]:
		statement = (
			select(Dataset)
			.order_by(Dataset.created_at.desc())
			.offset(offset)
			.limit(limit)
		)

		return list(db.scalars(statement).all())
