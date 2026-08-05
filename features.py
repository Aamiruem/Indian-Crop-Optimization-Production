from __future__ import annotations

import numpy as np
import pandas as pd

from src.config import MODEL_INPUT_FEATURES, TARGET


VALID_RANGES = {
    "area_hectares": (0.05, 1_000_000),
    "rainfall_mm": (0, 5_000),
    "avg_temperature_c": (-5, 55),
    "humidity_pct": (0, 100),
    "soil_ph": (3, 10),
    "nitrogen_kg_ha": (0, 500),
    "phosphorus_kg_ha": (0, 300),
    "potassium_kg_ha": (0, 400),
    "irrigation_pct": (0, 100),
    "previous_production_tonnes": (0, 50_000_000),
    "fertilizer_kg_ha": (0, 1_000),
    "pesticide_kg_ha": (0, 50),
    TARGET: (0.0001, 250),
}


def quality_report(df: pd.DataFrame) -> dict[str, int | float]:
    numeric = df.select_dtypes(include=np.number)
    outliers = 0
    for column in numeric.columns:
        series = numeric[column].dropna()
        if series.empty:
            continue
        q1, q3 = series.quantile([0.25, 0.75])
        iqr = q3 - q1
        if iqr > 0:
            outliers += int(((series < q1 - 1.5 * iqr) | (series > q3 + 1.5 * iqr)).sum())
    return {
        "rows": int(len(df)),
        "columns": int(df.shape[1]),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "outlier_cells_iqr": outliers,
        "completeness_pct": round((1 - df.isna().sum().sum() / max(1, df.size)) * 100, 2),
    }


def clean_crop_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, object]]:
    """Validate, impute, de-duplicate and winsorize raw crop records."""
    df = raw.copy()
    before = quality_report(df)
    issues: list[str] = []

    original_rows = len(df)
    subset = [column for column in df.columns if column != "record_id"]
    df = df.drop_duplicates(subset=subset, keep="first")
    issues.append(f"Removed {original_rows - len(df):,} duplicate records")

    for column, (minimum, maximum) in VALID_RANGES.items():
        if column not in df.columns:
            continue
        numeric = pd.to_numeric(df[column], errors="coerce")
        invalid = numeric.notna() & ~numeric.between(minimum, maximum)
        if invalid.any():
            issues.append(f"Converted {int(invalid.sum()):,} invalid {column} values to missing")
            numeric.loc[invalid] = np.nan
        df[column] = numeric

    df = df.dropna(subset=[TARGET, "crop", "season", "state"])

    numeric_columns = [column for column in MODEL_INPUT_FEATURES if column in df.columns and column not in ["state", "season", "crop", "soil_type"]]
    for column in numeric_columns:
        group_median = df.groupby(["crop", "season"], observed=True)[column].transform("median")
        df[column] = df[column].fillna(group_median).fillna(df[column].median())

    categorical_columns = ["state", "district", "season", "crop", "soil_type"]
    for column in categorical_columns:
        if column in df.columns:
            mode = df[column].mode(dropna=True)
            df[column] = df[column].fillna(mode.iloc[0] if not mode.empty else "Unknown")

    # Robust winsorization protects models from injected and collection outliers.
    clip_columns = [
        "area_hectares",
        "rainfall_mm",
        "nitrogen_kg_ha",
        "phosphorus_kg_ha",
        "potassium_kg_ha",
        "fertilizer_kg_ha",
        "pesticide_kg_ha",
        "previous_production_tonnes",
    ]
    clip_limits: dict[str, list[float]] = {}
    for column in clip_columns:
        lower, upper = df[column].quantile([0.01, 0.99])
        clip_limits[column] = [round(float(lower), 4), round(float(upper), 4)]
        df[column] = df[column].clip(lower, upper)

    if "production_tonnes" in df.columns:
        df["production_tonnes"] = df[TARGET] * df["area_hectares"]

    df = df.sort_values(["year", "state", "crop"]).reset_index(drop=True)
    after = quality_report(df)
    report: dict[str, object] = {
        "before": before,
        "after": after,
        "actions": issues,
        "clip_limits": clip_limits,
    }
    return df, report


def model_frame(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    missing = [column for column in MODEL_INPUT_FEATURES + [TARGET] if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df[MODEL_INPUT_FEATURES].copy(), df[TARGET].astype(float).copy()
