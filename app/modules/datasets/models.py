import uuid

from datetime import datetime
from sqlalchemy import BigInteger, DateTime, Integer, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.modules.profiling.models import DatasetProfile

class Dataset(Base):
	__tablename__ = "datasets"

	# Unique identifier
	id: Mapped[uuid.UUID] = mapped_column(
		Uuid,
		primary_key=True,
		default=uuid.uuid4,
	)

	# Name of the imported file
	filename: Mapped[str] = mapped_column(
		String(255),
		nullable=False,
	)

	# File size in bytes
	file_size_bytes: Mapped[int] = mapped_column(
		BigInteger,
		nullable=False,
	)

	# Number of lines
	row_count: Mapped[int | None] = mapped_column(
		Integer,
		nullable=True,
	)

	# Nombre de colonnes
	column_count: Mapped[int | None] = mapped_column(
		Integer,
		nullable=True,
	)

	# Date d'importation
	created_at: Mapped[datetime] = mapped_column(
		DateTime(timezone=True),
		server_default=func.now(),
		nullable=False,
	)

	storage_path: Mapped[str] = mapped_column(
	    String(500),
	    nullable=False,
	)

	profile: Mapped["DatasetProfile"] = relationship(
	    back_populates="dataset",
	    uselist=False,
	    cascade="all, delete-orphan",
	)