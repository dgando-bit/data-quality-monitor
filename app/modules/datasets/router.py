
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.datasets.exceptions import DatasetNotFoundError
from app.modules.datasets.schemas import DatasetResponse
from app.modules.datasets.service import DatasetService


router = APIRouter(prefix="/datasets", tags=["Datasets"])


@router.get(
    "/",
    response_model=list[DatasetResponse],
)
def list_datasets(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return DatasetService.list_datasets(
        db,
        offset=offset,
        limit=limit,
    )


@router.get(
    "/{dataset_id}",
    response_model=DatasetResponse,
)
def get_dataset(
    dataset_id: UUID,
    db: Session = Depends(get_db),
):
    try:
        return DatasetService.get_dataset(db, dataset_id)
    except DatasetNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
