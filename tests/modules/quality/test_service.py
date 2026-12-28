
import pytest

from app.modules.quality.service import QualityService


def test_quality_score_without_issues():
    report_data = {
        "missing_values": {"total_missing": 0},
        "duplicates": {"duplicate_count": 0},
        "outliers": {"total_outliers": 0},
        "total_cells": 100,
    }

    score = QualityService.calculate_quality_score(report_data)

    assert score == 100.0


def test_quality_score_with_issues():
    report_data = {
        "missing_values": {"total_missing": 5},
        "duplicates": {"duplicate_count": 3},
        "outliers": {"total_outliers": 2},
        "total_cells": 100,
    }

    score = QualityService.calculate_quality_score(report_data)

    assert score == 90.0


def test_quality_score_cannot_be_negative():
    report_data = {
        "missing_values": {"total_missing": 80},
        "duplicates": {"duplicate_count": 30},
        "outliers": {"total_outliers": 20},
        "total_cells": 100,
    }

    score = QualityService.calculate_quality_score(report_data)

    assert score == 0.0


def test_quality_score_with_empty_dataset():
    report_data = {
        "missing_values": {"total_missing": 0},
        "duplicates": {"duplicate_count": 0},
        "outliers": {"total_outliers": 0},
        "total_cells": 0,
    }

    score = QualityService.calculate_quality_score(report_data)

    assert score == 100.0
