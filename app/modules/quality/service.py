
from uuid import UUID

import pandas as pd
from sqlalchemy.orm import Session

from app.core.csv_reader import read_csv
from app.modules.datasets.repository import DatasetRepository
from app.modules.quality.analyzer import Analyzer
from app.modules.quality.models import QualityReport
from app.modules.quality.repository import QualityRepository


class QualityService:

    @staticmethod
    def calculate_quality_score(report_data: dict) -> float:
        """
        Calculates a global quality score between 0 and 100.
        """

        missing_count = report_data["missing_values"]["total_missing"]
        duplicate_count = report_data["duplicates"]["duplicate_count"]
        outlier_count = report_data["outliers"]["total_outliers"]

        # Total number of cells
        total_cells = report_data["total_cells"]

        if total_cells == 0:
            return 100.0

        total_issues = missing_count + duplicate_count + outlier_count

        score = max(0.0, 100 - (total_issues / total_cells * 100))

        return round(score, 2)

    @staticmethod
    def run_quality_check(
        db: Session,
        dataset_id: UUID,
    ) -> QualityReport:

        # 1. Retrieve dataset
        dataset = DatasetRepository.get_by_id(db, dataset_id)

        if dataset is None:
            raise ValueError(f"Dataset {dataset_id} not found")

        # 2. Load CSV
        df = read_csv(dataset.storage_path)

        # 3. Analyze dataset
        report_data = Analyzer.analyze(df)

        # 4. Add dataset metadata
        report_data["total_cells"] = int(df.size)

        # 5. Calculate score
        quality_score = QualityService.calculate_quality_score(report_data)

        # 6. Create quality report
        report = QualityReport(
            dataset_id=dataset_id,
            quality_score=quality_score,
            report_data=report_data,
        )

        try:
            QualityRepository.create(db, report)
            db.commit()
            db.refresh(report)
            return report
        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_quality_reports(
            db: Session,
            dataset_id: UUID,
            offset: int = 0,
            limit: int = 20,
    ) -> dict[str, list[QualityReport] | int]:

        dataset = DatasetRepository.get_by_id(db, dataset_id)

        if dataset is None:
            raise ValueError(f"Dataset {dataset_id} not found")

        reports = QualityRepository.list_by_dataset_id(
            db, dataset_id, offset=offset, limit=limit
        )

        total = QualityRepository.count_by_dataset_id(db, dataset_id)

        return {
            "items": reports,
            "total": total,
            "offset": offset,
            "limit": limit,
        }

    @staticmethod
    def get_quality_report(
            db: Session,
            report_id: UUID,
    ) -> QualityReport:

        report = QualityRepository.get_by_id(db, report_id)

        if report is None:
            raise ValueError(f"Quality report {report_id} not found")

        return report
