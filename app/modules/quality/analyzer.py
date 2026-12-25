
import pandas as pd


class Analyzer:

    @staticmethod
    def detect_missing_values(df: pd.DataFrame) -> dict:
        result = {}

        for col in df.columns:
            series = df[col]
            missing_count = int(series.isna().sum())

            missing_percentage = (
                missing_count / len(df) * 100
                if len(df) > 0 else 0.0
            )

            result[col] = {
                "missing_count": missing_count,
                "missing_percentage": round(missing_percentage, 2),
            }

        return {
            "total_missing": sum(
                item["missing_count"] for item in result.values()
            ),
            "columns": result,
        }

    @staticmethod
    def detect_duplicates(df: pd.DataFrame) -> dict:
        duplicate_count = int(df.duplicated().sum())

        duplicate_percentage = (
            duplicate_count / len(df) * 100
            if len(df) > 0 else 0.0
        )

        return {
            "duplicate_count": duplicate_count,
            "duplicate_percentage": round(duplicate_percentage, 2),
        }

    @staticmethod
    def detect_outliers(df: pd.DataFrame) -> dict:
        result = {}
        total_outliers = 0

        for col in df.select_dtypes(include="number").columns:
            series = df[col].dropna()

            if series.empty:
                continue

            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)
            iqr = q3 - q1

            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr

            outlier_count = int(
                ((series < lower_bound) | (series > upper_bound)).sum()
            )

            result[col] = {
                "outlier_count": outlier_count,
                "lower_bound": float(lower_bound),
                "upper_bound": float(upper_bound),
            }

            total_outliers += outlier_count

        return {
            "total_outliers": total_outliers,
            "columns": result,
        }

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:
        return {
            "missing_values": Analyzer.detect_missing_values(df),
            "duplicates": Analyzer.detect_duplicates(df),
            "outliers": Analyzer.detect_outliers(df),
        }
