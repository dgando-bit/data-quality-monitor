
from uuid import UUID

from app.modules.quality.schemas import QualityReportResponse
from app.modules.quality.service import QualityService
from sqlalchemy.orm import Session


class ExportService:

    @staticmethod
    def export_quality_report(db: Session, report_id: UUID) -> dict:
        report = QualityService.get_quality_report(db, report_id)

        response = QualityReportResponse.model_validate(report)

        return response.model_dump(mode="json")
