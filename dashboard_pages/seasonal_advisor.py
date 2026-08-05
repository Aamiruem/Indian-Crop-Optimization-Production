from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.advisory import current_indian_season, recommend_crops
from src.config import ROOT_DIR
from src.india_reference import STATE_PROFILES, crop_display_name, soil_display_name
from src.ui import section
from src.visuals import style_figure


SEASON_IMAGES = {
    "Kharif": ROOT_DIR / "assets" / "images" / "kharif-season.png",
    "Rabi": ROOT_DIR / "assets" / "images" / "rabi-season.png",
    "Zaid": ROOT_DIR / "assets" / "images" / "zaid-horticulture.png",
    "Whole Year": ROOT_DIR / "assets" / "images" / "zaid-horticulture.png",
    "Perennial": ROOT_DIR / "assets" / "images" / "zaid-horticulture.png",
}


def render(states: pd.DataFrame, soils: pd.DataFrame) -> None:
    section(
        "Seasonal decision support",
        "Which crop and soil combination deserves focus?",
        "Rank crops using region, season, soil, water availability, temperature, and reference rainfall—then inspect the reasons behind every score.",
    )
    current = current_indian_season()
    c1, c2, c3, c4 = st.columns(4)
    state = c1.selectbox("State / union territory", states["state"].tolist(), key="advisor_state")
    season_options = ["Kharif", "Rabi", "Zaid", "Whole Year", "Perennial"]
    season = c2.selectbox("Planning season", season_options, index=season_options.index(current))
    state_soils = list(STATE_PROFILES[state]["soils"])
    all_soils = soils["soil_type"].tolist()
    soil = c3.selectbox(
        "Available soil · उपलब्ध मिट्टी",
        state_soils + [item for item in all_soils if item not in state_soils],
        format_func=soil_display_name,
    )
    water = c4.selectbox("Water availability", ["Low", "Medium", "High"], index=1)

    a, b = st.columns([.95, 1.05])
    with a:
        st.image(str(SEASON_IMAGES[season]), use_container_width=True)
        st.markdown(f'<div class="image-caption"><b>{season} planning view</b><span>{state} · {soil_display_name(soil)} · {water} water</span></div>', unsafe_allow_html=True)
    with b:
        profile = STATE_PROFILES[state]
        temperature = st.slider("Expected mean temperature (°C)", 5.0, 40.0, float(profile["temperature"]), .5)
        rainfall = st.slider("Expected annual/seasonal rainfall signal (mm)", 100, 3500, int(profile["rainfall"]), 25)
        suggestions = recommend_crops(state, season, soil, water, temperature, rainfall, top_n=12)
        top = suggestions.iloc[0]
        top_crop_label = crop_display_name(str(top["crop"]))
        st.markdown(
            f"""
            <div class="recommendation-hero">
              <span class="label">Top focus crop · {top['suitability_score']:.0f}/100</span>
              <h2>{top_crop_label}</h2>
              <p>{top['why'].capitalize()}.</p>
              <div class="recommendation-meta"><span>{top['crop_group']}</span><span>{top['water_need']} water</span><span>{top['optimum_temperature_c']} °C optimum</span><span>{top['optimum_rainfall_mm']} mm rainfall</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    chart = suggestions.head(10).sort_values("suitability_score").copy()
    chart["crop_name"] = chart["crop"].map(crop_display_name)
    fig = px.bar(chart, x="suitability_score", y="crop_name", orientation="h", color="crop_group", text="suitability_score", title="Transparent crop-suitability ranking", labels={"suitability_score": "Suitability / 100", "crop_name": "Crop · फसल"})
    fig.update_traces(textposition="outside")
    st.plotly_chart(style_figure(fig, 480), use_container_width=True)

    tabs = st.tabs(["Crop shortlist", "Soil focus guide", "How scoring works"])
    with tabs[0]:
        suggestions_view = suggestions.copy()
        suggestions_view.insert(0, "crop_name_bilingual", suggestions_view["crop"].map(crop_display_name))
        st.dataframe(suggestions_view, hide_index=True, use_container_width=True, height=430)
        st.download_button("Download seasonal shortlist", suggestions.to_csv(index=False).encode("utf-8"), f"{state.lower().replace(' ', '_')}_{season.lower()}_crop_shortlist.csv", "text/csv", type="primary")
    with tabs[1]:
        soil_view = soils.copy()
        soil_view["regional_priority"] = soil_view["soil_type"].apply(lambda item: "Primary" if item in state_soils else "Alternative")
        soil_view = soil_view.sort_values("regional_priority", ascending=False)
        st.dataframe(soil_view[["soil_name_bilingual", "regional_priority", "texture", "strength", "focus"]], hide_index=True, use_container_width=True)
    with tabs[2]:
        st.markdown("""
        <div class="score-grid">
          <div><strong>30 points</strong><span>Season compatibility</span></div>
          <div><strong>24 points</strong><span>Soil compatibility</span></div>
          <div><strong>18 points</strong><span>Representative state crop</span></div>
          <div><strong>14 points</strong><span>Water-need match</span></div>
          <div><strong>9 points</strong><span>Temperature proximity</span></div>
          <div><strong>5 points</strong><span>Rainfall proximity</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.warning("Scores are transparent academic decision rules. Confirm with soil testing, local extension guidance, cultivar choice, water access, pest history, and market conditions.")
