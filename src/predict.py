from __future__ import annotations

import joblib
import pandas as pd

from src.config import MODEL_INPUT_FEATURES, MODEL_PATH


def load_model(path=MODEL_PATH):
    return joblib.load(path)


def predict_yield(model, record: dict[str, object]) -> float:
    frame = pd.DataFrame([{column: record[column] for column in MODEL_INPUT_FEATURES}])
    return max(0.0, float(model.predict(frame)[0]))


def predict_batch(model, frame: pd.DataFrame) -> pd.DataFrame:
    missing = [column for column in MODEL_INPUT_FEATURES if column not in frame.columns]
    if missing:
        raise ValueError(f"Upload is missing required columns: {', '.join(missing)}")
    result = frame.copy()
    result["predicted_yield_tonnes_per_hectare"] = model.predict(result[MODEL_INPUT_FEATURES]).clip(min=0)
    return result
