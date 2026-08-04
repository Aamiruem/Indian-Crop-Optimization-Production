from __future__ import annotations

import pandas as pd
import streamlit as st

from src.ui import card, hero, section
from src.visuals import model_comparison_chart


def render(df: pd.DataFrame, comparison: pd.DataFrame, metadata: dict[str, object]) -> None:
    hero()
    metrics = metadata["metrics"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Validated records", f"{metadata['data_rows_validated']:,}", help="Records retained after the quality pipeline")
    c2.metric("Best model", str(metadata["best_model"]), help="Selected using test-set RMSE")
    c3.metric("Test MAE", f"{metrics['MAE']:.3f} t/ha", help="Mean absolute error")
    c4.metric("Test R²", f"{metrics['R2']:.3f}", help="Proportion of target variance explained")

    section(
        "Featured case study",
        "From scattered farm records to decision-support evidence",
        "The system combines a reusable data-quality workflow, leakage-aware feature engineering, model comparison, explainability, and interactive scenario analysis.",
    )
    cols = st.columns(4)
    with cols[0]:
        card("◫", "Problem", "Yield planning becomes difficult when soil, rainfall, temperature, crop selection, and production history are analysed separately.", "Why")
    with cols[1]:
        card("⌁", "Solution", "A reproducible ML pipeline validates data, engineers agronomic interactions, compares regression models, and serves predictions.", "How")
    with cols[2]:
        card("◎", "Inputs", "Climate, soil, nutrients, farm area, crop, season, state, irrigation, input intensity, and historical production.", "Data")
    with cols[3]:
        card("↗", "Evidence", "MAE, RMSE, R², MAPE, generalization gap, permutation importance, residuals, and actual-versus-predicted plots.", "Trust")

    section("Model workflow", "Four clear stages", "Each stage leaves an inspectable output so the result can be reviewed and reproduced.")
    st.markdown(
        """
        <div class="pipeline-strip">
          <div class="pipeline-node"><small>01</small><strong>Validate & clean</strong><span>Missing values · duplicates · ranges · outliers</span></div>
          <div class="pipeline-node"><small>02</small><strong>Engineer features</strong><span>Climate stress · nutrients · water · history</span></div>
          <div class="pipeline-node"><small>03</small><strong>Train & compare</strong><span>Ridge · Gradient Boosting · Random Forest · Extra Trees</span></div>
          <div class="pipeline-node"><small>04</small><strong>Evaluate & serve</strong><span>Errors · plots · model card · interactive prediction</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.2, .8])
    with left:
        st.plotly_chart(model_comparison_chart(comparison), use_container_width=True)
    with right:
        section("Input coverage", "Five feature groups")
        feature_cards = [
            ("🌦", "Climate", "Rainfall · temperature · humidity"),
            ("◒", "Soil", "Type · pH · N · P · K"),
            ("▦", "Farm", "Area · irrigation · fertilizer · pesticide"),
            ("♧", "Crop", "Crop type · growing season"),
            ("↺", "History", "Previous production · year · state"),
        ]
        for icon, title, copy in feature_cards:
            st.markdown(f'<div class="feature-card" style="height:auto;margin-bottom:.55rem;padding:.75rem .9rem"><h3 style="margin:0">{icon} &nbsp;{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)

    section("Data snapshot", "What the validated dataset contains")
    d1, d2, d3, d4 = st.columns(4)
    d1.metric("Crops", f"{df['crop'].nunique()}")
    d2.metric("States", f"{df['state'].nunique()}")
    d3.metric("Seasons", f"{df['season'].nunique()}")
    d4.metric("Years", f"{int(df['year'].min())}–{int(df['year'].max())}")
    st.markdown('<div class="warning-note">This dashboard uses a reproducible synthetic academic dataset. The displayed model metrics are produced by the included training run, but real agricultural decisions require authoritative local data and agronomic review.</div>', unsafe_allow_html=True)
