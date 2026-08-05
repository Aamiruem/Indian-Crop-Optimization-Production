from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import TARGET
from src.india_reference import crop_display_name
from src.ui import section
from src.visuals import PALETTE, style_figure


def render(data: pd.DataFrame, states: pd.DataFrame, crops: pd.DataFrame, soils: pd.DataFrame) -> None:
    section(
        "India intelligence",
        "National crop, climate, and soil atlas",
        "Explore representative agricultural profiles for all 28 states and 8 union territories, backed by the expanded synthetic modelling dataset.",
    )
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("India coverage", f"{states['state'].nunique()} regions", "28 states + 8 UTs")
    m2.metric("Crop catalogue", f"{crops['crop'].nunique()} crops", f"{crops['crop_group'].nunique()} groups")
    m3.metric("Soil guide", f"{soils['soil_type'].nunique()} types")
    m4.metric("Model records", f"{len(data):,}", f"{data['year'].min()}–{data['year'].max()}")

    left, right = st.columns([1.25, .75])
    with left:
        map_fig = px.scatter_geo(
            states,
            lat="latitude",
            lon="longitude",
            color="agro_climate_zone",
            size="reference_annual_rainfall_mm",
            hover_name="state",
            hover_data={
                "administrative_type": True,
                "capital": True,
                "dominant_soils_bilingual": True,
                "major_crops_bilingual": True,
                "latitude": False,
                "longitude": False,
                "reference_annual_rainfall_mm": ":,.0f",
            },
            color_discrete_sequence=PALETTE,
            title="Representative state and UT agriculture profiles",
        )
        map_fig.update_geos(
            fitbounds="locations",
            visible=True,
            showcountries=True,
            countrycolor="#b7c8bb",
            showland=True,
            landcolor="#eef4e9",
            showocean=True,
            oceancolor="#e8f3f5",
        )
        st.plotly_chart(style_figure(map_fig, 600), use_container_width=True)
    with right:
        state = st.selectbox("Focus state / union territory", states["state"].tolist())
        profile = states.loc[states["state"].eq(state)].iloc[0]
        st.markdown(
            f"""
            <div class="atlas-profile">
              <div class="label">{profile['administrative_type']}</div>
              <h2>{state}</h2>
              <p class="atlas-capital">● {profile['capital']} · {profile['agro_climate_zone']}</p>
              <div class="atlas-stat-grid">
                <div><span>Annual rainfall</span><strong>{profile['reference_annual_rainfall_mm']:,.0f} mm</strong></div>
                <div><span>Mean temperature</span><strong>{profile['reference_mean_temperature_c']:.1f} °C</strong></div>
              </div>
              <p><b>Dominant soils · प्रमुख मिट्टी</b><br>{profile['dominant_soils_bilingual'].replace(' | ', '<br>')}</p>
              <p><b>Representative crops · प्रमुख फसलें</b><br>{profile['major_crops_bilingual'].replace(' | ', '<br>')}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        focus = data[data["state"].eq(state)]
        if not focus.empty:
            crop_yield = focus.groupby("crop", observed=True)[TARGET].mean().nlargest(8).sort_values().reset_index()
            crop_yield["crop_name"] = crop_yield["crop"].map(crop_display_name)
            fig = px.bar(crop_yield, x=TARGET, y="crop_name", orientation="h", color=TARGET, color_continuous_scale=["#dff3d8", "#1f7a4d"], title="Modelled average yield", labels={TARGET: "Yield (t/ha)", "crop_name": "Crop · फसल"})
            st.plotly_chart(style_figure(fig, 330), use_container_width=True)

    st.markdown("#### Compare all regions")
    f1, f2, f3 = st.columns([.8, 1, 1.2])
    admin_types = f1.multiselect("Administrative type", sorted(states["administrative_type"].unique()), default=sorted(states["administrative_type"].unique()))
    zones = f2.multiselect("Agro-climate zone", sorted(states["agro_climate_zone"].unique()), placeholder="All zones")
    search = f3.text_input("Search state, crop, soil, or zone", placeholder="Example: Bihar, rice, alluvial…")
    view = states[states["administrative_type"].isin(admin_types)].copy()
    if zones:
        view = view[view["agro_climate_zone"].isin(zones)]
    if search:
        searchable = view.astype(str).agg(" ".join, axis=1).str.lower()
        view = view[searchable.str.contains(search.lower(), regex=False)]
    st.dataframe(
        view[["state", "administrative_type", "capital", "agro_climate_zone", "dominant_soils_bilingual", "major_crops_bilingual", "reference_annual_rainfall_mm", "reference_mean_temperature_c"]],
        use_container_width=True,
        hide_index=True,
        height=450,
    )
    st.caption("Coverage is representative and designed for this synthetic academic system; it is not an official state agricultural census.")
