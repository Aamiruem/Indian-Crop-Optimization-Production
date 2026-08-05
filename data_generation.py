from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_PATH = DATA_DIR / "raw" / "crop_yield_raw.csv"
PROCESSED_DATA_PATH = DATA_DIR / "processed" / "crop_yield_processed.csv"
ROTATION_GUIDE_PATH = DATA_DIR / "reference" / "crop_rotation_guide.csv"
INDIA_STATES_PATH = DATA_DIR / "reference" / "india_states_and_uts.csv"
CROP_CATALOG_PATH = DATA_DIR / "reference" / "india_crop_catalog.csv"
SOIL_CATALOG_PATH = DATA_DIR / "reference" / "india_soil_guide.csv"
MODEL_DIR = ROOT_DIR / "models"
MODEL_PATH = MODEL_DIR / "best_model.joblib"
METADATA_PATH = MODEL_DIR / "metadata.json"
COMPARISON_PATH = MODEL_DIR / "model_comparison.csv"
PREDICTIONS_PATH = MODEL_DIR / "evaluation_predictions.csv"
IMPORTANCE_PATH = MODEL_DIR / "feature_importance.csv"

RANDOM_STATE = 42
TARGET = "yield_tonnes_per_hectare"

CATEGORICAL_FEATURES = [
    "state",
    "season",
    "crop",
    "soil_type",
]

NUMERIC_FEATURES = [
    "year",
    "area_hectares",
    "rainfall_mm",
    "avg_temperature_c",
    "humidity_pct",
    "soil_ph",
    "nitrogen_kg_ha",
    "phosphorus_kg_ha",
    "potassium_kg_ha",
    "irrigation_pct",
    "previous_production_tonnes",
    "fertilizer_kg_ha",
    "pesticide_kg_ha",
]

MODEL_INPUT_FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES

FEATURE_GROUPS = {
    "Climate": ["rainfall_mm", "avg_temperature_c", "humidity_pct"],
    "Soil": [
        "soil_type",
        "soil_ph",
        "nitrogen_kg_ha",
        "phosphorus_kg_ha",
        "potassium_kg_ha",
    ],
    "Farm": [
        "area_hectares",
        "irrigation_pct",
        "fertilizer_kg_ha",
        "pesticide_kg_ha",
    ],
    "Crop": ["crop", "season"],
    "History": ["previous_production_tonnes", "year", "state"],
}
