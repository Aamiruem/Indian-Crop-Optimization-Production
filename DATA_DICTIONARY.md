"""Optional TensorFlow/Keras regression experiment.

Install requirements-advanced.txt before running this script. The main
Streamlit application does not require TensorFlow, keeping deployment lighter.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import MODEL_DIR, MODEL_INPUT_FEATURES, PROCESSED_DATA_PATH, RANDOM_STATE, TARGET  # noqa: E402
from src.features import AgriculturalFeatureEngineer  # noqa: E402


def main() -> None:
    try:
        import tensorflow as tf
        from tensorflow import keras
    except ImportError as exc:
        raise SystemExit(
            "TensorFlow is optional. Install it with: pip install -r requirements-advanced.txt"
        ) from exc

    tf.keras.utils.set_random_seed(RANDOM_STATE)
    data = pd.read_csv(PROCESSED_DATA_PATH)
    X = data[MODEL_INPUT_FEATURES]
    y = data[TARGET].astype("float32")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=data["crop"]
    )

    engineer = AgriculturalFeatureEngineer()
    train_engineered = engineer.fit_transform(X_train)
    test_engineered = engineer.transform(X_test)
    preprocessor = ColumnTransformer(
        [
            (
                "numeric",
                Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", RobustScaler())]),
                make_column_selector(dtype_include=np.number),
            ),
            (
                "categorical",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
                    ]
                ),
                make_column_selector(dtype_exclude=np.number),
            ),
        ],
        verbose_feature_names_out=False,
    )
    train_matrix = preprocessor.fit_transform(train_engineered).astype("float32")
    test_matrix = preprocessor.transform(test_engineered).astype("float32")

    network = keras.Sequential(
        [
            keras.layers.Input(shape=(train_matrix.shape[1],)),
            keras.layers.Dense(128, activation="relu"),
            keras.layers.BatchNormalization(),
            keras.layers.Dropout(0.18),
            keras.layers.Dense(64, activation="relu"),
            keras.layers.Dropout(0.10),
            keras.layers.Dense(32, activation="relu"),
            keras.layers.Dense(1),
        ],
        name="crop_yield_regressor",
    )
    network.compile(optimizer=keras.optimizers.Adam(learning_rate=0.001), loss="huber", metrics=["mae"])
    callbacks = [
        keras.callbacks.EarlyStopping(monitor="val_loss", patience=12, restore_best_weights=True),
        keras.callbacks.ReduceLROnPlateau(monitor="val_loss", patience=6, factor=0.5, min_lr=1e-5),
    ]
    history = network.fit(
        train_matrix,
        y_train.to_numpy(),
        validation_split=0.18,
        epochs=120,
        batch_size=64,
        callbacks=callbacks,
        verbose=1,
    )
    prediction = network.predict(test_matrix, verbose=0).reshape(-1)
    metrics = {
        "MAE": float(mean_absolute_error(y_test, prediction)),
        "RMSE": float(np.sqrt(mean_squared_error(y_test, prediction))),
        "R2": float(r2_score(y_test, prediction)),
        "epochs_trained": len(history.history["loss"]),
    }

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    network.save(MODEL_DIR / "neural_yield_model.keras")
    joblib.dump({"feature_engineer": engineer, "preprocessor": preprocessor}, MODEL_DIR / "neural_preprocessing.joblib")
    (MODEL_DIR / "neural_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    pd.DataFrame(history.history).to_csv(MODEL_DIR / "neural_training_history.csv", index=False)
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
