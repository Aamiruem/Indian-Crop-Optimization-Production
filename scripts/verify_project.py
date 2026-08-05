from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import (  # noqa: E402
    COMPARISON_PATH,
    CROP_CATALOG_PATH,
    IMPORTANCE_PATH,
    INDIA_STATES_PATH,
    METADATA_PATH,
    MODEL_INPUT_FEATURES,
    MODEL_PATH,
    PREDICTIONS_PATH,
    PROCESSED_DATA_PATH,
    RAW_DATA_PATH,
    ROTATION_GUIDE_PATH,
    SOIL_CATALOG_PATH,
)


def main() -> None:
    required = [
        RAW_DATA_PATH,
        PROCESSED_DATA_PATH,
        ROTATION_GUIDE_PATH,
        INDIA_STATES_PATH,
        CROP_CATALOG_PATH,
        SOIL_CATALOG_PATH,
        MODEL_PATH,
        METADATA_PATH,
        COMPARISON_PATH,
        PREDICTIONS_PATH,
        IMPORTANCE_PATH,
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.exists()]
    if missing:
        raise SystemExit(f"Missing artifacts: {', '.join(missing)}. Run python scripts/bootstrap.py")

    data = pd.read_csv(PROCESSED_DATA_PATH)
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    states = pd.read_csv(INDIA_STATES_PATH)
    crops = pd.read_csv(CROP_CATALOG_PATH)
    soils = pd.read_csv(SOIL_CATALOG_PATH)
    crop_images = list((ROOT / "assets" / "images" / "crops").glob("*.webp"))
    model = joblib.load(MODEL_PATH)
    predictions = model.predict(data[MODEL_INPUT_FEATURES].head(12))

    checks = {
        "processed_rows_positive": len(data) > 500,
        "required_inputs_present": set(MODEL_INPUT_FEATURES).issubset(data.columns),
        "required_inputs_complete": int(data[MODEL_INPUT_FEATURES].isna().sum().sum()) == 0,
        "predictions_finite": bool(np.isfinite(predictions).all()),
        "predictions_non_negative": bool((predictions >= 0).all()),
        "metric_r2_valid": -1 <= float(metadata["metrics"]["R2"]) <= 1,
        "metric_rmse_positive": float(metadata["metrics"]["RMSE"]) > 0,
        "india_regions_complete": states["state"].nunique() == 36,
        "state_data_coverage_complete": data["state"].nunique() == 36,
        "crop_catalog_broad": crops["crop"].nunique() >= 40,
        "crop_model_coverage_broad": data["crop"].nunique() >= 40,
        "crop_names_bilingual": crops["crop_hindi"].notna().all(),
        "soil_names_bilingual": soils["soil_type_hindi"].notna().all(),
        "crop_image_catalog_complete": len(crop_images) == crops["crop"].nunique() == 45,
    }
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
    if not all(checks.values()):
        raise SystemExit("Project verification failed")
    print(f"PASS  model={metadata['best_model']} rows={len(data):,} sample_prediction={predictions[0]:.4f}")


if __name__ == "__main__":
    main()
