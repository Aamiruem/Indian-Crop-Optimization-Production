from __future__ import annotations

from datetime import datetime

import numpy as np
import pandas as pd

from src.india_reference import CROP_PROFILES, STATE_PROFILES


WATER_LEVEL = {"Low": 1, "Medium": 2, "High": 3}


def current_indian_season(month: int | None = None) -> str:
    month = month or datetime.now().month
    if month in [6, 7, 8, 9, 10]:
        return "Kharif"
    if month in [11, 12, 1, 2, 3]:
        return "Rabi"
    return "Zaid"


def recommend_crops(
    state: str,
    season: str,
    soil_type: str,
    water_available: str,
    temperature_c: float | None = None,
    annual_rainfall_mm: float | None = None,
    top_n: int = 10,
) -> pd.DataFrame:
    state_profile = STATE_PROFILES[state]
    temperature_c = float(temperature_c if temperature_c is not None else state_profile["temperature"])
    annual_rainfall_mm = float(annual_rainfall_mm if annual_rainfall_mm is not None else state_profile["rainfall"])
    rows: list[dict[str, object]] = []

    for crop, profile in CROP_PROFILES.items():
        state_match = crop in state_profile["crops"]
        season_match = season in profile["seasons"] or "Whole Year" in profile["seasons"] or "Perennial" in profile["seasons"]
        soil_match = soil_type in profile["soils"]
        water_gap = abs(WATER_LEVEL[water_available] - WATER_LEVEL[str(profile["water_need"])])
        temp_gap = abs(temperature_c - float(profile["temp_opt"]))
        rain_ratio = abs(annual_rainfall_mm - float(profile["rain_opt"])) / max(float(profile["rain_opt"]), 1)

        score = (
            18 * int(state_match)
            + 30 * int(season_match)
            + 24 * int(soil_match)
            + max(0, 14 - 7 * water_gap)
            + max(0, 9 - 1.5 * temp_gap)
            + max(0, 5 - 5 * rain_ratio)
        )
        reasons = []
        if state_match:
            reasons.append("representative state crop")
        if season_match:
            reasons.append(f"fits {season}")
        if soil_match:
            reasons.append(f"suited to {soil_type.lower()} soil")
        if water_gap == 0:
            reasons.append("water need matches")
        rows.append(
            {
                "crop": crop,
                "crop_group": profile["group"],
                "suitability_score": round(float(np.clip(score, 0, 100)), 1),
                "typical_seasons": " · ".join(profile["seasons"]),
                "suitable_soils": " · ".join(profile["soils"]),
                "water_need": profile["water_need"],
                "optimum_temperature_c": profile["temp_opt"],
                "optimum_rainfall_mm": profile["rain_opt"],
                "reference_yield_t_ha": profile["base_yield"],
                "why": ", ".join(reasons) if reasons else "requires local validation",
            }
        )
    return pd.DataFrame(rows).sort_values(["suitability_score", "crop"], ascending=[False, True]).head(top_n).reset_index(drop=True)
