
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.exports.service import ExportService


router = APIRouter(tags=["Exports"])


@router.get("/quality-reports/{report_id}/export")
def export_quality_report(
    report_id: UUID,
    db: Session = Depends(get_db),
):
    try:
        report_data = ExportService.export_quality_report(db, report_id)

        return JSONResponse(
            content=report_data,
            headers={
                "Content-Disposition": (
                    f'attachment; filename="quality-report-{report_id}.json"'
                )
            },
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc),
        ) from exc
