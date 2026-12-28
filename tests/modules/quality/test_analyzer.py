
import pandas as pd
import pytest

from app.modules.quality.analyzer import Analyzer


def test_detect_missing_values():
    df = pd.DataFrame({
        "name": ["Alice", None, "Charlie"],
        "age": [25, 30, None],
    })

    result = Analyzer.detect_missing_values(df)

    assert result["total_missing"] == 2
    assert result["columns"]["name"]["missing_count"] == 1
    assert result["columns"]["age"]["missing_count"] == 1
    assert result["columns"]["name"]["missing_percentage"] == 33.33


def test_detect_duplicates():
    df = pd.DataFrame({
        "name": ["Alice", "Bob", "Alice"],
        "age": [25, 30, 25],
    })

    result = Analyzer.detect_duplicates(df)

    assert result["duplicate_count"] == 1
    assert result["duplicate_percentage"] == 33.33


def test_detect_outliers():
    df = pd.DataFrame({
        "age": [20, 21, 22, 23, 24, 100],
    })

    result = Analyzer.detect_outliers(df)

    assert result["total_outliers"] == 1
    assert result["columns"]["age"]["outlier_count"] == 1


def test_analyze_returns_all_checks():
    df = pd.DataFrame({
        "age": [20, 21, 22, 23, 24, 100],
        "name": ["Alice", "Bob", None, "David", "Eve", "Frank"],
    })

    result = Analyzer.analyze(df)

    assert "missing_values" in result
    assert "duplicates" in result
    assert "outliers" in result
