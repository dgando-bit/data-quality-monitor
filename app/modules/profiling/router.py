from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db

from app.modules.profiling.service import ProfilingService
from app.modules.profiling.schemas import DatasetProfileResponse
from app.modules.profiling.exceptions import DatasetProfileNotFoundError

router = APIRouter(prefix="/datasets", tags=["Profiling"])


@router.get(
	"/{dataset_id}/profile",
	response_model=DatasetProfileResponse,
)
def get_dataset_profile(
		dataset_id: UUID,
		db: Session = Depends(get_db),
):
	try:
		return ProfilingService.get_profile(db, dataset_id)

	except DatasetProfileNotFoundError as exc:
		raise HTTPException(
			status_code=404,
			detail=str(exc),
		) from exc
