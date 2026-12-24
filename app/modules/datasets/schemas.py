
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class DatasetResponse(BaseModel):
    id: UUID
    filename: str
    file_size_bytes: int
    row_count: int | None
    column_count: int | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
