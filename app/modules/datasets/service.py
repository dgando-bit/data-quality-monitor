import uuid
import pandas as pd

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.csv_reader import read_csv
from app.modules.datasets.exceptions import DatasetNotFoundError
from app.modules.datasets.models import Dataset
from app.modules.datasets.repository import DatasetRepository
from app.modules.datasets.storage import DatasetStorage
from io import BytesIO

from app.modules.profiling.repository import ProfilingRepository
from app.modules.profiling.service import DataProfiler
from app.modules.profiling.models import DatasetProfile


class DatasetService:

	@staticmethod
	def create_dataset(
			db: Session,
			filename: str,
			file_size_bytes: int,
			storage_path: str,
			row_count: int | None = None,
			column_count: int | None = None,
	) -> Dataset:
		dataset = Dataset(
			filename=filename,
			file_size_bytes=file_size_bytes,
			storage_path=storage_path,
			row_count=row_count,
			column_count=column_count,
		)

		try:
			created_dataset = DatasetRepository.create(db, dataset)
			db.commit()
			db.refresh(created_dataset)

			return created_dataset

		except Exception:
			db.rollback()
			raise

	@staticmethod
	def get_dataset(db: Session, dataset_id) -> Dataset:
		dataset = DatasetRepository.get_by_id(db, dataset_id)

		if dataset is None:
			raise DatasetNotFoundError(
				f"Dataset with ID {dataset_id} was not found."
			)

		return dataset

	@staticmethod
	def list_datasets(
			db: Session,
			offset: int = 0,
			limit: int = 20,
	) -> list[Dataset]:
		return DatasetRepository.list_all(
			db,
			offset=offset,
			limit=limit,
		)

	@staticmethod
	def upload_dataset(
			db: Session,
			filename: str,
			content: bytes,
			file_size_bytes: int,
	) -> Dataset:

		dataset_id = uuid.uuid4()

		# Lecture et analyse du CSV
		df = read_csv(BytesIO(content))

		row_count = len(df)
		column_count = len(df.columns)

		profile_data = DataProfiler.profile(df)

		# Stockage physique du fichier
		storage = DatasetStorage(settings.storage_root)
		file_path = storage.save(dataset_id, content)

		# Création du dataset
		dataset = Dataset(
			id=dataset_id,
			filename=filename,
			file_size_bytes=file_size_bytes,
			row_count=row_count,
			column_count=column_count,
			storage_path=str(file_path),
		)

		# Création du profil associé
		dataset_profile = DatasetProfile(
			dataset_id=dataset_id,
			profile_data=profile_data,
		)

		try:
			DatasetRepository.create(db, dataset)

			ProfilingRepository.create(db, dataset_profile)

			db.commit()
			db.refresh(dataset)

			return dataset

		except Exception:
			db.rollback()
			storage.delete(dataset_id)
			raise
