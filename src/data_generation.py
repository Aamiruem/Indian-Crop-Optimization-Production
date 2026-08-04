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

from src.config import RANDOM_STATE, RAW_DATA_PATH, ROTATION_GUIDE_PATH


STATES = {
    "Bihar": ["West Champaran", "Patna", "Muzaffarpur"],
    "Punjab": ["Ludhiana", "Amritsar", "Patiala"],
    "Haryana": ["Hisar", "Karnal", "Rohtak"],
    "Uttar Pradesh": ["Lucknow", "Varanasi", "Meerut"],
    "Rajasthan": ["Jaipur", "Kota", "Udaipur"],
    "Madhya Pradesh": ["Indore", "Bhopal", "Jabalpur"],
    "Maharashtra": ["Nashik", "Pune", "Nagpur"],
    "Gujarat": ["Ahmedabad", "Rajkot", "Surat"],
    "West Bengal": ["Bardhaman", "Nadia", "Murshidabad"],
    "Karnataka": ["Mysuru", "Belagavi", "Dharwad"],
}

CROPS = [
    "Rice",
    "Wheat",
    "Maize",
    "Sugarcane",
    "Cotton",
    "Groundnut",
    "Soybean",
    "Mustard",
    "Chickpea",
    "Potato",
]
SEASONS = ["Kharif", "Rabi", "Zaid", "Whole Year"]
SOILS = ["Alluvial", "Black", "Red", "Laterite", "Sandy", "Loamy", "Clay"]

CROP_BASE_YIELD = {
    "Rice": 3.8,
    "Wheat": 3.5,
    "Maize": 3.2,
    "Sugarcane": 71.0,
    "Cotton": 1.9,
    "Groundnut": 2.1,
    "Soybean": 1.8,
    "Mustard": 1.6,
    "Chickpea": 1.5,
    "Potato": 24.0,
}
CROP_RAIN_OPTIMUM = {
    "Rice": 1_250,
    "Wheat": 650,
    "Maize": 800,
    "Sugarcane": 1_350,
    "Cotton": 850,
    "Groundnut": 750,
    "Soybean": 900,
    "Mustard": 550,
    "Chickpea": 500,
    "Potato": 650,
}
CROP_TEMP_OPTIMUM = {
    "Rice": 27,
    "Wheat": 21,
    "Maize": 25,
    "Sugarcane": 28,
    "Cotton": 27,
    "Groundnut": 26,
    "Soybean": 25,
    "Mustard": 20,
    "Chickpea": 21,
    "Potato": 19,
}


def _sample_crop_for_season(rng: np.random.Generator, season: str) -> str:
    choices = {
        "Kharif": ["Rice", "Maize", "Cotton", "Groundnut", "Soybean"],
        "Rabi": ["Wheat", "Mustard", "Chickpea", "Potato", "Maize"],
        "Zaid": ["Maize", "Groundnut", "Potato", "Rice"],
        "Whole Year": ["Sugarcane", "Potato", "Rice", "Maize"],
    }
    return str(rng.choice(choices[season]))


def generate_crop_data(rows: int = 6_400, seed: int = RANDOM_STATE) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    state_names = list(STATES)
    records: list[dict[str, object]] = []

    soil_effect = {
        "Alluvial": 0.10,
        "Black": 0.08,
        "Red": -0.03,
        "Laterite": -0.08,
        "Sandy": -0.10,
        "Loamy": 0.12,
        "Clay": 0.02,
    }
    season_effect = {"Kharif": 0.04, "Rabi": 0.07, "Zaid": -0.02, "Whole Year": 0.09}

    for idx in range(rows):
        state = str(rng.choice(state_names))
        district = str(rng.choice(STATES[state]))
        season = str(rng.choice(SEASONS, p=[0.40, 0.36, 0.10, 0.14]))
        crop = _sample_crop_for_season(rng, season)
        soil = str(rng.choice(SOILS, p=[0.24, 0.15, 0.13, 0.08, 0.10, 0.20, 0.10]))
        year = int(rng.integers(2010, 2025))

        area = float(np.exp(rng.normal(5.25, 1.02)))
        rainfall = float(np.clip(rng.normal(CROP_RAIN_OPTIMUM[crop], 270), 180, 2_350))
        temperature = float(np.clip(rng.normal(CROP_TEMP_OPTIMUM[crop], 4.0), 12, 39))
        humidity = float(np.clip(45 + rainfall / 36 + rng.normal(0, 8), 28, 96))
        soil_ph = float(np.clip(rng.normal(6.6, 0.72), 4.3, 8.7))
        nitrogen = float(np.clip(rng.normal(86, 24), 20, 165))
        phosphorus = float(np.clip(rng.normal(47, 15), 8, 105))
        potassium = float(np.clip(rng.normal(52, 17), 10, 125))
        irrigation = float(np.clip(rng.beta(2.5, 2.0) * 100, 2, 100))
        fertilizer = float(np.clip(rng.normal(125, 38), 20, 260))
        pesticide = float(np.clip(rng.normal(2.6, 0.9), 0.2, 6.8))

        rain_fit = np.exp(-((rainfall - CROP_RAIN_OPTIMUM[crop]) / 650) ** 2)
        temp_fit = np.exp(-((temperature - CROP_TEMP_OPTIMUM[crop]) / 9.0) ** 2)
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
        yield_value = max(0.25, CROP_BASE_YIELD[crop] * technology_trend * (factor + noise))
        previous_yield = max(0.2, yield_value * rng.normal(0.96, 0.10))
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


def write_demo_data(rows: int = 6_400, seed: int = RANDOM_STATE, path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    clean_base = generate_crop_data(rows=rows, seed=seed)
    dirty = inject_quality_issues(clean_base, seed=seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    dirty.to_csv(path, index=False)
    ROTATION_GUIDE_PATH.parent.mkdir(parents=True, exist_ok=True)
    generate_rotation_guide().to_csv(ROTATION_GUIDE_PATH, index=False)
    return dirty


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the academic crop-yield demo dataset.")
    parser.add_argument("--rows", type=int, default=6_400)
    parser.add_argument("--seed", type=int, default=RANDOM_STATE)
    args = parser.parse_args()
    data = write_demo_data(rows=args.rows, seed=args.seed)
    print(f"Generated {len(data):,} raw rows at {RAW_DATA_PATH}")


if __name__ == "__main__":
    main()
