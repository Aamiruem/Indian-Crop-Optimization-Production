from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import TARGET
from src.india_reference import crop_display_name, soil_display_name
from src.ui import section
from src.visuals import PALETTE, correlation_heatmap, style_figure


def render(df: pd.DataFrame) -> None:
    section("Exploratory analysis", "Patterns, drivers, and agronomic relationships", "Explore distributions and associations before interpreting any model result.")

    crop = st.selectbox(
        "Focus crop · मुख्य फसल",
        ["All crops", *sorted(df["crop"].unique())],
        format_func=lambda value: "All crops · सभी फसलें" if value == "All crops" else crop_display_name(value),
    )
    view = df if crop == "All crops" else df[df["crop"].eq(crop)]

    tab1, tab2, tab3 = st.tabs(["Yield patterns", "Climate & soil", "Correlations"])
    with tab1:
        a, b = st.columns(2)
        with a:
            fig = px.histogram(view, x=TARGET, color="season", nbins=45, marginal="box", opacity=.78, color_discrete_sequence=PALETTE, title="Yield distribution", labels={TARGET: "Yield (t/ha)"})
            st.plotly_chart(style_figure(fig, 460), use_container_width=True)
        with b:
            summary = view.groupby(["crop", "season"], observed=True)[TARGET].mean().reset_index()
            summary["crop_name"] = summary["crop"].map(crop_display_name)
            fig = px.bar(summary, x="crop_name", y=TARGET, color="season", barmode="group", color_discrete_sequence=PALETTE, title="Average yield by crop and season", labels={TARGET: "Yield (t/ha)", "crop_name": "Crop · फसल"})
            st.plotly_chart(style_figure(fig, 460), use_container_width=True)
        yearly = view.groupby(["year", "crop"], observed=True)[TARGET].mean().reset_index()
        yearly["crop_name"] = yearly["crop"].map(crop_display_name)
        fig = px.line(yearly, x="year", y=TARGET, color="crop_name", color_discrete_sequence=PALETTE, title="Yield trend over time", labels={TARGET: "Yield (t/ha)", "year": "Year", "crop_name": "Crop · फसल"})
        st.plotly_chart(style_figure(fig), use_container_width=True)

    with tab2:
        a, b = st.columns(2)
        with a:
            sample = view.sample(min(1_800, len(view)), random_state=42).copy()
            sample["crop_name"] = sample["crop"].map(crop_display_name)
            sample["soil_name"] = sample["soil_type"].map(soil_display_name)
            fig = px.scatter(sample, x="rainfall_mm", y=TARGET, color="crop_name", size="irrigation_pct", opacity=.55, color_discrete_sequence=PALETTE, title="Rainfall, irrigation, and yield", labels={TARGET: "Yield (t/ha)", "rainfall_mm": "Rainfall (mm)", "crop_name": "Crop · फसल"})
            st.plotly_chart(style_figure(fig, 470), use_container_width=True)
        with b:
            fig = px.scatter(sample, x="avg_temperature_c", y=TARGET, color="soil_name", opacity=.58, color_discrete_sequence=PALETTE, title="Temperature, soil, and yield", labels={TARGET: "Yield (t/ha)", "avg_temperature_c": "Temperature (°C)", "soil_name": "Soil · मिट्टी"})
            st.plotly_chart(style_figure(fig, 470), use_container_width=True)
        soil = view.groupby("soil_type", observed=True)[TARGET].agg(["mean", "median", "count"]).reset_index().sort_values("mean")
        soil["soil_name"] = soil["soil_type"].map(soil_display_name)
        fig = px.bar(soil, x="mean", y="soil_name", orientation="h", color="count", color_continuous_scale=["#eaf4dd", "#1f7a4d"], title="Average yield by soil type", labels={"mean": "Average yield (t/ha)", "soil_name": "Soil type · मिट्टी प्रकार"})
        st.plotly_chart(style_figure(fig), use_container_width=True)

    with tab3:
        columns = ["rainfall_mm", "avg_temperature_c", "humidity_pct", "soil_ph", "nitrogen_kg_ha", "phosphorus_kg_ha", "potassium_kg_ha", "irrigation_pct", "fertilizer_kg_ha", "previous_production_tonnes", TARGET]
        st.plotly_chart(correlation_heatmap(view, columns), use_container_width=True)
        st.caption("Correlation measures linear association, not causation. Crop-specific scale differences and engineered data-generation relationships can influence this view.")
