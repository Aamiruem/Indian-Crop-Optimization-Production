from __future__ import annotations

import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.ensemble import ExtraTreesRegressor, GradientBoostingRegressor, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler

from src.config import (
    COMPARISON_PATH,
    IMPORTANCE_PATH,
    METADATA_PATH,
    MODEL_DIR,
    MODEL_PATH,
    PREDICTIONS_PATH,
    PROCESSED_DATA_PATH,
    RANDOM_STATE,
    TARGET,
)
from src.data_pipeline import clean_crop_data, model_frame, quality_report
from src.features import AgriculturalFeatureEngineer


def _preprocessor() -> ColumnTransformer:
    numeric_pipeline = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", RobustScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        [
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    return ColumnTransformer(
        [
            ("numeric", numeric_pipeline, make_column_selector(dtype_include=np.number)),
            ("categorical", categorical_pipeline, make_column_selector(dtype_exclude=np.number)),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def _candidate_models(fast: bool = False) -> dict[str, object]:
    trees = 90 if fast else 260
    return {
        "Ridge Baseline": Ridge(alpha=1.0),
        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=90 if fast else 220,
            learning_rate=0.045,
            max_depth=3,
            loss="huber",
            random_state=RANDOM_STATE,
        ),
        "Random Forest": RandomForestRegressor(
            n_estimators=trees,
            min_samples_leaf=2,
            max_features=0.8,
            n_jobs=-1,
            random_state=RANDOM_STATE,
        ),
        "Extra Trees": ExtraTreesRegressor(
            n_estimators=trees,
            min_samples_leaf=2,
            max_features=0.9,
            n_jobs=-1,
            random_state=RANDOM_STATE,
        ),
    }


def _build_pipeline(model: object) -> Pipeline:
    return Pipeline(
        [
            ("feature_engineering", AgriculturalFeatureEngineer()),
            ("preprocess", _preprocessor()),
            ("model", model),
        ]
    )


def _metrics(y_true: pd.Series, prediction: np.ndarray) -> dict[str, float]:
    return {
        "MAE": float(mean_absolute_error(y_true, prediction)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, prediction))),
        "R2": float(r2_score(y_true, prediction)),
        "MAPE": float(np.mean(np.abs((y_true.to_numpy() - prediction) / np.maximum(np.abs(y_true.to_numpy()), 0.25))) * 100),
    }


def train_and_save(raw: pd.DataFrame, fast: bool = False) -> dict[str, object]:
    cleaned, cleaning_report = clean_crop_data(raw)
    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(PROCESSED_DATA_PATH, index=False)

    X, y = model_frame(cleaned)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=cleaned.loc[X.index, "crop"]
    )

    comparison_rows: list[dict[str, object]] = []
    fitted: dict[str, Pipeline] = {}
    test_predictions: dict[str, np.ndarray] = {}
    for name, estimator in _candidate_models(fast=fast).items():
        pipeline = _build_pipeline(estimator)
        pipeline.fit(X_train, y_train)
        prediction = pipeline.predict(X_test)
        train_prediction = pipeline.predict(X_train)
        metrics = _metrics(y_test, prediction)
        comparison_rows.append(
            {
                "model": name,
                **metrics,
                "Train_R2": float(r2_score(y_train, train_prediction)),
                "generalization_gap": float(r2_score(y_train, train_prediction) - metrics["R2"]),
            }
        )
        fitted[name] = pipeline
        test_predictions[name] = prediction

    comparison = pd.DataFrame(comparison_rows).sort_values(["RMSE", "MAE"]).reset_index(drop=True)
    best_name = str(comparison.loc[0, "model"])
    best_model = fitted[best_name]
    best_prediction = test_predictions[best_name]
    best_metrics = _metrics(y_test, best_prediction)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_model, MODEL_PATH, compress=3)
    comparison.to_csv(COMPARISON_PATH, index=False)

    prediction_frame = X_test.copy()
    prediction_frame["actual_yield"] = y_test.to_numpy()
    prediction_frame["predicted_yield"] = best_prediction
    prediction_frame["residual"] = y_test.to_numpy() - best_prediction
    prediction_frame.to_csv(PREDICTIONS_PATH, index=False)

    sample_size = min(900, len(X_test))
    sampled_X = X_test.sample(sample_size, random_state=RANDOM_STATE)
    sampled_y = y_test.loc[sampled_X.index]
    importance = permutation_importance(
        best_model,
        sampled_X,
        sampled_y,
        scoring="neg_mean_absolute_error",
        n_repeats=4 if not fast else 2,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    importance_frame = pd.DataFrame(
        {
            "feature": X.columns,
            "importance": importance.importances_mean,
            "importance_std": importance.importances_std,
        }
    ).sort_values("importance", ascending=False)
    importance_frame.to_csv(IMPORTANCE_PATH, index=False)

    crop_ranges = (
        cleaned.groupby("crop", observed=True)[TARGET]
        .agg(["min", "median", "max", "mean", "std"])
        .round(4)
        .fillna(0)
        .to_dict(orient="index")
    )
    metadata: dict[str, object] = {
        "project": "India Crop Yield & Seasonal Intelligence System",
        "author": "Aamir Husain Azad",
        "status": "Completed academic major project",
        "trained_at_utc": datetime.now(timezone.utc).isoformat(),
        "data_rows_raw": int(len(raw)),
        "data_rows_validated": int(len(cleaned)),
        "training_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "coverage": {
            "states_and_union_territories": int(cleaned["state"].nunique()),
            "crops": int(cleaned["crop"].nunique()),
            "soils": int(cleaned["soil_type"].nunique()),
            "seasons": int(cleaned["season"].nunique()),
        },
        "target": TARGET,
        "best_model": best_name,
        "metrics": {key: round(value, 5) for key, value in best_metrics.items()},
        "cleaning_report": cleaning_report,
        "processed_quality": quality_report(cleaned),
        "crop_yield_ranges": crop_ranges,
        "runtime": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "scikit_learn": sklearn.__version__,
        },
        "disclaimer": "Synthetic academic demonstration data; not validated for real farm decisions.",
    }
    METADATA_PATH.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return metadata


def load_metadata(path: Path = METADATA_PATH) -> dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))
