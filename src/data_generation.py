"""Create a reproducible agricultural dataset with realistic quality issues.

The generated data is an academic demonstration dataset. It is not suitable for
real agronomic or financial decisions without validation against authoritative
local agricultural data.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from src.config import (
    CROP_CATALOG_PATH,
    INDIA_STATES_PATH,
    RANDOM_STATE,
    RAW_DATA_PATH,
    ROTATION_GUIDE_PATH,
    SOIL_CATALOG_PATH,
)
from src.india_reference import (
    CROP_PROFILES,
    SOIL_PROFILES,
    STATE_PROFILES,
    crop_catalog_dataframe,
    soil_catalog_dataframe,
    state_catalog_dataframe,
)


SEASONS = ["Kharif", "Rabi", "Zaid", "Whole Year", "Perennial"]


def _sample_crop_for_state_and_season(rng: np.random.Generator, state: str, season: str) -> str:
    state_crops = list(STATE_PROFILES[state]["crops"])
    choices = [crop for crop in state_crops if season in CROP_PROFILES[crop]["seasons"]]
    if not choices:
        choices = [crop for crop, profile in CROP_PROFILES.items() if season in profile["seasons"]]
    return str(rng.choice(choices))


def generate_crop_data(rows: int = 12_000, seed: int = RANDOM_STATE) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    state_names = list(STATE_PROFILES)
    records: list[dict[str, object]] = []

    soil_effect = {
        "Alluvial": 0.10,
        "Black": 0.08,
        "Red": -0.03,
        "Laterite": -0.08,
        "Sandy": -0.10,
        "Loamy": 0.12,
        "Clay": 0.02,
        "Mountain": -0.01,
        "Desert": -0.10,
        "Saline": -0.13,
        "Peaty": 0.04,
    }
    season_effect = {"Kharif": 0.04, "Rabi": 0.07, "Zaid": -0.02, "Whole Year": 0.09, "Perennial": 0.06}

    for idx in range(rows):
        state = str(rng.choice(state_names))
        state_profile = STATE_PROFILES[state]
        district = str(rng.choice(state_profile["districts"]))
        season = str(rng.choice(SEASONS, p=[0.38, 0.32, 0.09, 0.09, 0.12]))
        crop = _sample_crop_for_state_and_season(rng, state, season)
        crop_profile = CROP_PROFILES[crop]
        preferred_soils = [soil for soil in state_profile["soils"] if soil in crop_profile["soils"]]
        soil_pool = preferred_soils or list(state_profile["soils"])
        soil = str(rng.choice(soil_pool))
        year = int(rng.integers(2010, 2025))

        area = float(np.exp(rng.normal(5.25, 1.02)))
        rain_centre = 0.72 * float(crop_profile["rain_opt"]) + 0.28 * float(state_profile["rainfall"])
        temp_centre = 0.72 * float(crop_profile["temp_opt"]) + 0.28 * float(state_profile["temperature"])
        rainfall = float(np.clip(rng.normal(rain_centre, max(120, rain_centre * 0.18)), 60, 3_600))
        temperature = float(np.clip(rng.normal(temp_centre, 3.2), 4, 42))
        humidity = float(np.clip(40 + rainfall / 42 + rng.normal(0, 8), 20, 97))
        soil_ph = float(np.clip(rng.normal(6.6, 0.72), 4.3, 8.7))
        nitrogen = float(np.clip(rng.normal(86, 24), 20, 165))
        phosphorus = float(np.clip(rng.normal(47, 15), 8, 105))
        potassium = float(np.clip(rng.normal(52, 17), 10, 125))
        irrigation = float(np.clip(rng.beta(2.5, 2.0) * 100, 2, 100))
        fertilizer = float(np.clip(rng.normal(125, 38), 20, 260))
        pesticide = float(np.clip(rng.normal(2.6, 0.9), 0.2, 6.8))

        rain_fit = np.exp(-((rainfall - float(crop_profile["rain_opt"])) / max(450, float(crop_profile["rain_opt"]) * 0.48)) ** 2)
        temp_fit = np.exp(-((temperature - float(crop_profile["temp_opt"])) / 8.0) ** 2)
        nutrient_fit = np.clip((0.5 * nitrogen + 0.3 * phosphorus + 0.2 * potassium) / 95, 0.45, 1.35)
        ph_fit = np.exp(-((soil_ph - 6.6) / 1.7) ** 2)
        water_security = np.clip(0.55 * rain_fit + 0.45 * irrigation / 100, 0.25, 1.15)
        technology_trend = 1 + 0.008 * (year - 2010)

        factor = (
            0.38
            + 0.22 * rain_fit
            + 0.14 * temp_fit
            + 0.11 * nutrient_fit
            + 0.07 * ph_fit
            + 0.08 * water_security
            + soil_effect[soil]
            + season_effect[season]
        )
        noise = rng.normal(0, 0.065)
        minimum_yield = max(0.001, float(crop_profile["base_yield"]) * 0.08)
        yield_value = max(minimum_yield, float(crop_profile["base_yield"]) * technology_trend * (factor + noise))
        previous_yield = max(minimum_yield, yield_value * rng.normal(0.96, 0.10))
        previous_production = previous_yield * area * rng.normal(1.0, 0.05)
        production = yield_value * area

        records.append(
            {
                "record_id": f"CY-{idx + 1:06d}",
                "state": state,
                "district": district,
                "year": year,
                "season": season,
                "crop": crop,
                "soil_type": soil,
                "area_hectares": round(area, 2),
                "rainfall_mm": round(rainfall, 2),
                "avg_temperature_c": round(temperature, 2),
                "humidity_pct": round(humidity, 2),
                "soil_ph": round(soil_ph, 2),
                "nitrogen_kg_ha": round(nitrogen, 2),
                "phosphorus_kg_ha": round(phosphorus, 2),
                "potassium_kg_ha": round(potassium, 2),
                "irrigation_pct": round(irrigation, 2),
                "fertilizer_kg_ha": round(fertilizer, 2),
                "pesticide_kg_ha": round(pesticide, 2),
                "previous_production_tonnes": round(previous_production, 2),
                "production_tonnes": round(production, 2),
                "yield_tonnes_per_hectare": round(yield_value, 4),
            }
        )

    return pd.DataFrame(records)


def inject_quality_issues(df: pd.DataFrame, seed: int = RANDOM_STATE) -> pd.DataFrame:
    """Inject missing values, invalid values, outliers, and duplicates for the cleaning lab."""
    rng = np.random.default_rng(seed + 7)
    dirty = df.copy()
    missing_columns = [
        "rainfall_mm",
        "avg_temperature_c",
        "soil_ph",
        "nitrogen_kg_ha",
        "irrigation_pct",
        "previous_production_tonnes",
        "soil_type",
    ]
    for column in missing_columns:
        count = max(1, int(len(dirty) * 0.012))
        indices = rng.choice(dirty.index, size=count, replace=False)
        dirty.loc[indices, column] = np.nan

    invalid_indices = rng.choice(dirty.index, size=18, replace=False)
    dirty.loc[invalid_indices[:6], "area_hectares"] = -1
    dirty.loc[invalid_indices[6:12], "soil_ph"] = 12.5
    dirty.loc[invalid_indices[12:], "humidity_pct"] = 125

    outlier_indices = rng.choice(dirty.index, size=18, replace=False)
    dirty.loc[outlier_indices[:9], "fertilizer_kg_ha"] *= 7
    dirty.loc[outlier_indices[9:], "rainfall_mm"] *= 4

    duplicate_rows = dirty.sample(42, random_state=seed)
    dirty = pd.concat([dirty, duplicate_rows], ignore_index=True)
    return dirty.sample(frac=1, random_state=seed).reset_index(drop=True)


def generate_rotation_guide() -> pd.DataFrame:
    rows = [
        ("Rice", "Chickpea", "Rabi", "Alluvial", 92, "Legume rotation supports nitrogen recovery after a cereal crop."),
        ("Rice", "Mustard", "Rabi", "Alluvial", 86, "Lower water demand and a different nutrient profile diversify the cycle."),
        ("Wheat", "Groundnut", "Kharif", "Loamy", 91, "A legume break can improve soil nitrogen and reduce cereal disease pressure."),
        ("Wheat", "Soybean", "Kharif", "Black", 88, "Soybean provides a nitrogen-fixing break before the next cereal season."),
        ("Maize", "Chickpea", "Rabi", "Loamy", 90, "Deep and shallow rooting patterns complement each other."),
        ("Maize", "Mustard", "Rabi", "Alluvial", 82, "Diversifies nutrient demand and seasonal water use."),
        ("Cotton", "Chickpea", "Rabi", "Black", 89, "Short-duration pulse rotation can support soil structure."),
        ("Cotton", "Wheat", "Rabi", "Alluvial", 78, "A cereal follow-up is practical where irrigation is available."),
        ("Sugarcane", "Groundnut", "Kharif", "Loamy", 87, "A legume break reduces continuous heavy-feeder pressure."),
        ("Sugarcane", "Chickpea", "Rabi", "Alluvial", 84, "Pulse rotation can lower input intensity after sugarcane."),
        ("Groundnut", "Wheat", "Rabi", "Loamy", 90, "Wheat benefits from residual nitrogen left by the legume."),
        ("Soybean", "Wheat", "Rabi", "Black", 94, "A widely used legume-to-cereal rotation with complementary nutrient demand."),
        ("Mustard", "Rice", "Kharif", "Alluvial", 83, "Seasonal shift supports a diversified oilseed-cereal sequence."),
        ("Chickpea", "Maize", "Kharif", "Loamy", 88, "Maize can use residual nitrogen from the pulse crop."),
        ("Potato", "Maize", "Kharif", "Alluvial", 81, "Changes rooting depth and lowers repeated tuber-crop disease pressure."),
    ]
    return pd.DataFrame(rows, columns=["previous_crop", "recommended_crop", "next_season", "preferred_soil", "base_score", "reason"])


def write_demo_data(rows: int = 12_000, seed: int = RANDOM_STATE, path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    clean_base = generate_crop_data(rows=rows, seed=seed)
    dirty = inject_quality_issues(clean_base, seed=seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    dirty.to_csv(path, index=False)
    ROTATION_GUIDE_PATH.parent.mkdir(parents=True, exist_ok=True)
    generate_rotation_guide().to_csv(ROTATION_GUIDE_PATH, index=False)
    state_catalog_dataframe().to_csv(INDIA_STATES_PATH, index=False)
    crop_catalog_dataframe().to_csv(CROP_CATALOG_PATH, index=False)
    soil_catalog_dataframe().to_csv(SOIL_CATALOG_PATH, index=False)
    return dirty


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the academic crop-yield demo dataset.")
    parser.add_argument("--rows", type=int, default=12_000)
    parser.add_argument("--seed", type=int, default=RANDOM_STATE)
    args = parser.parse_args()
    data = write_demo_data(rows=args.rows, seed=args.seed)
    print(f"Generated {len(data):,} raw rows at {RAW_DATA_PATH}")


if __name__ == "__main__":
    main()
