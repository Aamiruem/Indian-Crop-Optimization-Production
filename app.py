from __future__ import annotations

import json
import os

import streamlit as st

try:
    import joblib
except ModuleNotFoundError:
    st.set_page_config(page_title="Crop Yield Intelligence · Dependency setup", page_icon="🌱", layout="wide")
    st.error("Deployment dependency missing: joblib is not installed.")
    st.markdown(
        "Place **requirements.txt in the same GitHub directory as app.py**, commit it, "
        "then reboot the Streamlit Cloud app so dependencies are installed."
    )
    st.code("joblib==1.5.3\nscikit-learn==1.8.0", language="text")
    st.stop()

import pandas as pd

from dashboard_pages import (
    crop_library,
    data_explorer,
    documentation,
    eda,
    india_atlas,
    model_performance,
    overview,
    predictor,
    rotation_planner,
    seasonal_advisor,
    transformation,
    weather_intelligence,
)
from src.config import (
    COMPARISON_PATH,
    CROP_CATALOG_PATH,
    IMPORTANCE_PATH,
    INDIA_STATES_PATH,
    METADATA_PATH,
    MODEL_PATH,
    PREDICTIONS_PATH,
    PROCESSED_DATA_PATH,
    RAW_DATA_PATH,
    SOIL_CATALOG_PATH,
)
from src.data_generation import write_demo_data
from src.modeling import train_and_save
from src.ui import footer, inject_styles, navigate_to, sidebar_brand, topbar


st.set_page_config(
    page_title="Crop Yield Intelligence · Aamir Husain Azad",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={"About": "Agricultural Production & Crop Yield Prediction System by Aamir Husain Azad"},
)


def ensure_artifacts() -> None:
    references = [INDIA_STATES_PATH, CROP_CATALOG_PATH, SOIL_CATALOG_PATH]
    regenerated = False
    if not RAW_DATA_PATH.exists() or not all(path.exists() for path in references):
        write_demo_data()
        regenerated = True
    required = [PROCESSED_DATA_PATH, MODEL_PATH, METADATA_PATH, COMPARISON_PATH, PREDICTIONS_PATH, IMPORTANCE_PATH]
    if regenerated or not all(path.exists() for path in required):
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
        pd.read_csv(INDIA_STATES_PATH),
        pd.read_csv(CROP_CATALOG_PATH),
        pd.read_csv(SOIL_CATALOG_PATH),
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
    raw_df, clean_df, comparison_df, predictions_df, importance_df, metadata, states_df, crops_df, soils_df = load_data()

navigation_options = [
    "Overview",
    "Crop Image Library",
    "India Crop Atlas",
    "Weather Intelligence",
    "Seasonal Advisor",
    "Data Explorer",
    "EDA & Insights",
    "Transformation Lab",
    "Model Performance",
    "Yield Predictor",
    "Rotation Planner",
    "Project Hub",
]
initial_page = os.getenv("CROP_DASHBOARD_PAGE", "Overview")
if "active_page" not in st.session_state or st.session_state["active_page"] not in navigation_options:
    st.session_state["active_page"] = initial_page if initial_page in navigation_options else "Overview"

inject_styles()
topbar(metadata, st.session_state["active_page"])
sidebar_brand()
navigation_labels = {
    "Overview": "⌂  Overview",
    "Crop Image Library": "▧  Crop Images · फसल चित्र",
    "India Crop Atlas": "◉  India Crop Atlas",
    "Weather Intelligence": "☁  Weather Intelligence",
    "Seasonal Advisor": "✦  Seasonal Advisor",
    "Data Explorer": "▦  Data Explorer",
    "EDA & Insights": "↗  EDA & Insights",
    "Transformation Lab": "⚙  Transformation Lab",
    "Model Performance": "◎  Model Performance",
    "Yield Predictor": "◈  Yield Predictor",
    "Rotation Planner": "↻  Rotation Planner",
    "Project Hub": "◫  Project Hub",
}
st.sidebar.caption("PROJECT NAVIGATION")
for page in navigation_options:
    st.sidebar.button(
        navigation_labels[page],
        key=f"side_{page}",
        type="primary" if st.session_state["active_page"] == page else "secondary",
        use_container_width=True,
        on_click=navigate_to,
        args=(page,),
    )
navigation = st.session_state["active_page"]
st.sidebar.markdown("---")
st.sidebar.caption("MODEL STATUS")
st.sidebar.success(f"✓ {metadata['best_model']} ready")
st.sidebar.caption(f"R² {metadata['metrics']['R2']:.3f} · RMSE {metadata['metrics']['RMSE']:.3f} t/ha")
st.sidebar.markdown("---")
st.sidebar.caption(f"NATIONAL COVERAGE\n\n{states_df['state'].nunique()} regions · {crops_df['crop'].nunique()} crops · {soils_df['soil_type'].nunique()} soils")

if navigation == "Overview":
    overview.render(clean_df, comparison_df, metadata)
elif navigation == "Crop Image Library":
    crop_library.render(crops_df, soils_df)
elif navigation == "India Crop Atlas":
    india_atlas.render(clean_df, states_df, crops_df, soils_df)
elif navigation == "Weather Intelligence":
    weather_intelligence.render(states_df)
elif navigation == "Seasonal Advisor":
    seasonal_advisor.render(states_df, soils_df)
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
    documentation.render(metadata, states_df, crops_df, soils_df)

footer()
