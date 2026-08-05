from __future__ import annotations

import json

import joblib
import numpy as np
import pandas as pd

from src.advisory import recommend_crops
from src.config import CROP_CATALOG_PATH, INDIA_STATES_PATH, METADATA_PATH, MODEL_INPUT_FEATURES, MODEL_PATH, PROCESSED_DATA_PATH, RAW_DATA_PATH, SOIL_CATALOG_PATH, TARGET
from src.data_pipeline import clean_crop_data
from src.features import AgriculturalFeatureEngineer
from src.rotation import recommend_rotation
from src.weather_service import reference_weather, weather_label, weather_risks
from src.india_reference import CROP_HINDI_NAMES, SOIL_HINDI_NAMES, STATE_PROFILES, crop_image_slug
from src.config import ROOT_DIR


def test_cleaning_produces_complete_model_frame():
    raw = pd.read_csv(RAW_DATA_PATH)
    clean, report = clean_crop_data(raw)
    assert len(clean) < len(raw)
    assert clean[MODEL_INPUT_FEATURES + [TARGET]].isna().sum().sum() == 0
    assert report["after"]["duplicate_rows"] == 0
    assert clean["humidity_pct"].between(0, 100).all()
    assert clean["soil_ph"].between(3, 10).all()


def test_feature_engineering_is_target_leakage_safe():
    clean = pd.read_csv(PROCESSED_DATA_PATH)
    sample = clean[MODEL_INPUT_FEATURES].head(10)
    transformed = AgriculturalFeatureEngineer().fit_transform(sample)
    expected = {"nutrient_index", "water_availability_index", "climate_stress_index", "history_yield_proxy", "crop_season"}
    assert expected.issubset(transformed.columns)
    assert TARGET not in transformed.columns
    assert "production_tonnes" not in transformed.columns


def test_saved_model_generates_valid_predictions():
    clean = pd.read_csv(PROCESSED_DATA_PATH)
    model = joblib.load(MODEL_PATH)
    prediction = model.predict(clean[MODEL_INPUT_FEATURES].head(25))
    assert prediction.shape == (25,)
    assert np.isfinite(prediction).all()
    assert (prediction >= 0).all()


def test_metrics_and_rotation_outputs():
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    assert metadata["metrics"]["RMSE"] > 0
    assert metadata["metrics"]["R2"] <= 1
    recommendations = recommend_rotation("Rice", "Rabi", "Alluvial")
    assert len(recommendations) == 3
    assert recommendations["rotation_score"].between(0, 100).all()


def test_nationwide_reference_and_model_coverage():
    states = pd.read_csv(INDIA_STATES_PATH)
    crops = pd.read_csv(CROP_CATALOG_PATH)
    soils = pd.read_csv(SOIL_CATALOG_PATH)
    data = pd.read_csv(PROCESSED_DATA_PATH)
    assert states["state"].nunique() == 36
    assert set(states["state"]) == set(data["state"])
    assert crops["crop"].nunique() >= 40
    assert data["crop"].nunique() >= 40
    assert soils["soil_type"].nunique() >= 10
    assert crops["crop_hindi"].notna().all()
    assert soils["soil_type_hindi"].notna().all()


def test_bilingual_labels_and_crop_images_are_complete():
    assert len(CROP_HINDI_NAMES) == 45
    assert len(SOIL_HINDI_NAMES) == 11
    missing_images = [
        crop for crop in CROP_HINDI_NAMES
        if not (ROOT_DIR / "assets" / "images" / "crops" / f"{crop_image_slug(crop)}.webp").exists()
    ]
    assert missing_images == []


def test_seasonal_and_weather_advisory_are_explainable():
    suggestions = recommend_crops("Bihar", "Kharif", "Alluvial", "Medium", 27, 1100, top_n=8)
    assert len(suggestions) == 8
    assert suggestions["suitability_score"].between(0, 100).all()
    assert suggestions["why"].str.len().min() > 5
    baseline = reference_weather(STATE_PROFILES["Bihar"])
    assert baseline["current"]["temperature_2m"] > 0
    assert weather_label(61)[0] == "Light rain"
    assert len(weather_risks(baseline["current"])) >= 1
