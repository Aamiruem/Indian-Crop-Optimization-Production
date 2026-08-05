from __future__ import annotations

import pandas as pd
import streamlit as st

from src.config import ROOT_DIR
from src.ui import card, hero, section
from src.visuals import model_comparison_chart


def render(df: pd.DataFrame, comparison: pd.DataFrame, metadata: dict[str, object]) -> None:
    hero()
    metrics = metadata["metrics"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("India coverage", f"{df['state'].nunique()} regions", "28 states + 8 UTs")
    c2.metric("Crop intelligence", f"{df['crop'].nunique()} crops", f"{df['season'].nunique()} seasons")
    c3.metric("Validated records", f"{metadata['data_rows_validated']:,}", help="Records retained after the quality pipeline")
    c4.metric("Best model R²", f"{metrics['R2']:.3f}", str(metadata["best_model"]), help="Proportion of target variance explained")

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

    section("Intelligence suite", "One dashboard, five connected decisions", "Recognize crops visually, compare national context, use weather and seasonal guidance, then estimate yield without leaving the project.")
    suite = st.columns(5)
    items = [
        ("🖼️", "Crop Image Library", "Identify all 45 crops with optimized visuals, Hindi–English names, season, soil, water, temperature, and rainfall guidance."),
        ("🇮🇳", "India Crop Atlas", "Compare all states and UTs by representative crops, soil systems, climate zones, rainfall, and modelled yield."),
        ("🌦️", "Weather Intelligence", "Load current conditions and a seven-day outlook, then review threshold-based farm risk signals."),
        ("🌱", "Seasonal Advisor", "Rank crops by state, season, soil, water, temperature, and rainfall using transparent scores."),
        ("🧠", "Yield Predictor", "Estimate crop yield, batch-score CSV records, and compare management what-if scenarios."),
    ]
    for column, (icon, title, copy) in zip(suite, items):
        with column:
            card(icon, title, copy, "Explore")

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
    d2.metric("States & UTs", f"{df['state'].nunique()}")
    d3.metric("Seasons", f"{df['season'].nunique()}")
    d4.metric("Years", f"{int(df['year'].min())}–{int(df['year'].max())}")

    section("Seasonal crop gallery", "Indian farming across the year", "Generated project visuals ground the Kharif, Rabi, and Zaid recommendation experiences.")
    season_cols = st.columns(3)
    seasons = [
        ("Kharif", "Monsoon crops · rice, maize, cotton, soybean", "kharif-season.png"),
        ("Rabi", "Winter crops · wheat, mustard, chickpea, potato", "rabi-season.png"),
        ("Zaid & horticulture", "Summer crops · watermelon, cucumber, vegetables, orchard crops", "zaid-horticulture.png"),
    ]
    for column, (title, copy, filename) in zip(season_cols, seasons):
        with column:
            st.image(str(ROOT_DIR / "assets" / "images" / filename), use_container_width=True)
            st.markdown(f'<div class="image-caption"><b>{title}</b><span>{copy}</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="warning-note">This dashboard uses a reproducible synthetic academic dataset. The displayed model metrics are produced by the included training run, but real agricultural decisions require authoritative local data and agronomic review.</div>', unsafe_allow_html=True)
