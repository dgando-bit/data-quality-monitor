
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status, UploadFile, File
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


@router.post(
    "/",
    response_model=DatasetResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_dataset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only CSV files are accepted.",
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file is empty.",
        )

    return DatasetService.upload_dataset(
        db=db,
        filename=file.filename,
        content=content,
        file_size_bytes=len(content),
    )