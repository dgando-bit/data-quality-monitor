
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.quality.schemas import QualityReportListResponse, QualityReportResponse
from app.modules.quality.service import QualityService

router = APIRouter(tags=["Quality"])


@router.post(
    "/datasets/{dataset_id}/quality-checks",
    response_model=QualityReportResponse,
    status_code=201,
)
def run_quality_check(
    dataset_id: UUID,
    db: Session = Depends(get_db),
):
    try:
        report = QualityService.run_quality_check(db, dataset_id)

        return {
            "id": str(report.id),
            "dataset_id": str(report.dataset_id),
            "quality_score": report.quality_score,
            "report_data": report.report_data,
            "created_at": report.created_at,
        }

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get(
    "/datasets/{dataset_id}/quality-reports",
    response_model=QualityReportListResponse
)
def get_quality_reports(
    dataset_id: UUID,
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    try:
        reports = QualityService.get_quality_reports(
            db,
            dataset_id,
            offset=offset,
            limit=limit,
        )

        return reports

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.get("/quality-reports/{report_id}", response_model=QualityReportResponse)
def get_quality_report(
    report_id: UUID,
    db: Session = Depends(get_db),
):
    try:
        return QualityService.get_quality_report(db, report_id)

    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
