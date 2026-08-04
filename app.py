from __future__ import annotations

import json
import os

import joblib
import pandas as pd
import streamlit as st

from dashboard_pages import data_explorer, documentation, eda, model_performance, overview, predictor, rotation_planner, transformation
from src.config import COMPARISON_PATH, IMPORTANCE_PATH, METADATA_PATH, MODEL_PATH, PREDICTIONS_PATH, PROCESSED_DATA_PATH, RAW_DATA_PATH
from src.data_generation import write_demo_data
from src.modeling import train_and_save
from src.ui import footer, inject_styles, sidebar_brand, topbar


st.set_page_config(
    page_title="Crop Yield Intelligence · Aamir Husain Azad",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "Agricultural Production & Crop Yield Prediction System by Aamir Husain Azad"},
)


def ensure_artifacts() -> None:
    if not RAW_DATA_PATH.exists():
        write_demo_data()
    required = [PROCESSED_DATA_PATH, MODEL_PATH, METADATA_PATH, COMPARISON_PATH, PREDICTIONS_PATH, IMPORTANCE_PATH]
    if not all(path.exists() for path in required):
        train_and_save(pd.read_csv(RAW_DATA_PATH))


@st.cache_data(show_spinner=False)
def load_data():
    return (
        pd.read_csv(RAW_DATA_PATH),
        pd.read_csv(PROCESSED_DATA_PATH),
        pd.read_csv(COMPARISON_PATH),
        pd.read_csv(PREDICTIONS_PATH),
        pd.read_csv(IMPORTANCE_PATH),
        json.loads(METADATA_PATH.read_text(encoding="utf-8")),
    )


@st.cache_resource(show_spinner=False)
def load_model():
    try:
        return joblib.load(MODEL_PATH)
    except Exception:
        # Rebuild artifacts if a deployment uses an incompatible sklearn binary.
        train_and_save(pd.read_csv(RAW_DATA_PATH))
        return joblib.load(MODEL_PATH)


with st.spinner("Preparing the agricultural intelligence workspace…"):
    ensure_artifacts()
    raw_df, clean_df, comparison_df, predictions_df, importance_df, metadata = load_data()

inject_styles()
sidebar_brand()
navigation_options = [
    "Overview",
    "Data Explorer",
    "EDA & Insights",
    "Transformation Lab",
    "Model Performance",
    "Yield Predictor",
    "Rotation Planner",
    "Project Documentation",
]
initial_page = os.getenv("CROP_DASHBOARD_PAGE", "Overview")
initial_index = navigation_options.index(initial_page) if initial_page in navigation_options else 0
navigation = st.sidebar.radio(
    "Project navigation",
    navigation_options,
    index=initial_index,
    key="project_navigation",
    label_visibility="collapsed",
)
st.sidebar.markdown("---")
st.sidebar.caption("MODEL STATUS")
st.sidebar.success(f"✓ {metadata['best_model']} ready")
st.sidebar.caption(f"R² {metadata['metrics']['R2']:.3f} · RMSE {metadata['metrics']['RMSE']:.3f} t/ha")
st.sidebar.markdown("---")
st.sidebar.caption("Completed academic major project\n\nSynthetic demonstration data")

topbar()

if navigation == "Overview":
    overview.render(clean_df, comparison_df, metadata)
elif navigation == "Data Explorer":
    data_explorer.render(clean_df)
elif navigation == "EDA & Insights":
    eda.render(clean_df)
elif navigation == "Transformation Lab":
    transformation.render(raw_df, clean_df, metadata)
elif navigation == "Model Performance":
    model_performance.render(comparison_df, predictions_df, importance_df, metadata)
elif navigation == "Yield Predictor":
    predictor.render(clean_df, load_model(), metadata)
elif navigation == "Rotation Planner":
    rotation_planner.render(clean_df)
else:
    documentation.render(metadata)

footer()
