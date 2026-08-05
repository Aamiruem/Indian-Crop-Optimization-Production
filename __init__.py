from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


class AgriculturalFeatureEngineer(BaseEstimator, TransformerMixin):
    """Adds explainable agricultural interactions without using target leakage."""

    def fit(self, X: pd.DataFrame, y: pd.Series | None = None) -> "AgriculturalFeatureEngineer":
        return self

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        frame = X.copy()
        eps = 1e-6
        frame["nutrient_index"] = (
            0.50 * frame["nitrogen_kg_ha"]
            + 0.30 * frame["phosphorus_kg_ha"]
            + 0.20 * frame["potassium_kg_ha"]
        )
        frame["np_ratio"] = frame["nitrogen_kg_ha"] / (frame["phosphorus_kg_ha"] + eps)
        frame["water_availability_index"] = 0.65 * frame["rainfall_mm"] + 7.5 * frame["irrigation_pct"]
        frame["climate_stress_index"] = (
            (frame["avg_temperature_c"] - 25).abs() * (100 - frame["humidity_pct"]) / 100
        )
        frame["history_yield_proxy"] = frame["previous_production_tonnes"] / (frame["area_hectares"] + eps)
        frame["log_area"] = np.log1p(frame["area_hectares"].clip(lower=0))
        frame["log_previous_production"] = np.log1p(frame["previous_production_tonnes"].clip(lower=0))
        frame["input_intensity"] = frame["fertilizer_kg_ha"] + 12 * frame["pesticide_kg_ha"]
        frame["soil_ph_distance"] = (frame["soil_ph"] - 6.6).abs()
        frame["technology_year_index"] = frame["year"] - 2010
        frame["crop_season"] = frame["crop"].astype(str) + " · " + frame["season"].astype(str)
        return frame
