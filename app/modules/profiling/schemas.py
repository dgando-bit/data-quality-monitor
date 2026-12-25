from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class DatasetProfileResponse(BaseModel):
    dataset_id: UUID
    profile_data: dict[str, Any]

    model_config = ConfigDict(from_attributes=True)