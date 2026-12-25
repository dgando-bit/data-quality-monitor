from typing import Any

import pandas as pd


class DataProfiler:

	@staticmethod
	def profile(df: pd.DataFrame) -> dict:
		columns = {}

		for col in df.columns:
			series = df[col]
			missing_count = int(series.isna().sum())

			missing_percentage = (
				missing_count / len(df) * 100
				if len(df) > 0 else 0.0
			)

			column_profile: dict[str, Any] = {
				"data_type": str(series.dtype),
				"missing_count": missing_count,
				"missing_percentage": round(missing_percentage, 2),
				"unique_count": int(series.nunique()),
			}

			if pd.api.types.is_numeric_dtype(series):
				stats = {
					"min": series.min(),
					"max": series.max(),
					"mean": series.mean(),
					"median": series.median(),
					"std": series.std(),
				}

				column_profile["numeric_stats"] = {
					key: None if pd.isna(value) else float(value)
					for key, value in stats.items()
				}

			columns[col] = column_profile

		return {
			"row_count": len(df),
			"column_count": len(df.columns),
			"total_cells": int(df.size),
			"columns": columns,
		}