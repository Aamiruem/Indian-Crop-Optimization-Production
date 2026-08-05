from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.config import TARGET
from src.india_reference import crop_display_name, soil_display_name
from src.ui import section
from src.visuals import PALETTE, style_figure


def render(df: pd.DataFrame) -> None:
    section("Validated data", "Interactive agricultural data explorer", "Filter the processed records, inspect descriptive statistics, and export the exact view used for analysis.")

    with st.expander("Filter records", expanded=True):
        a, b, c, d = st.columns(4)
        states = a.multiselect("State", sorted(df["state"].unique()), placeholder="All states")
        crops = b.multiselect("Crop · फसल", sorted(df["crop"].unique()), placeholder="All crops", format_func=crop_display_name)
        seasons = c.multiselect("Season", sorted(df["season"].unique()), placeholder="All seasons")
        year_range = d.slider("Year", int(df["year"].min()), int(df["year"].max()), (int(df["year"].min()), int(df["year"].max())))

    filtered = df[df["year"].between(*year_range)].copy()
    if states:
        filtered = filtered[filtered["state"].isin(states)]
    if crops:
        filtered = filtered[filtered["crop"].isin(crops)]
    if seasons:
        filtered = filtered[filtered["season"].isin(seasons)]

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Filtered rows", f"{len(filtered):,}", delta=f"{len(filtered) / max(1, len(df)):.1%} of data")
    m2.metric("Average yield", f"{filtered[TARGET].mean():.2f} t/ha" if len(filtered) else "—")
    m3.metric("Total area", f"{filtered['area_hectares'].sum():,.0f} ha")
    m4.metric("Production", f"{filtered['production_tonnes'].sum():,.0f} t")

    if filtered.empty:
        st.warning("No records match this combination. Remove one or more filters.")
        return

    left, right = st.columns([1.05, .95])
    with left:
        crop_summary = filtered.groupby("crop", observed=True).agg(average_yield=(TARGET, "mean"), records=(TARGET, "size")).reset_index().sort_values("average_yield")
        crop_summary["crop_name"] = crop_summary["crop"].map(crop_display_name)
        fig = px.bar(crop_summary, x="average_yield", y="crop_name", orientation="h", color="records", color_continuous_scale=["#eaf4dd", "#1f7a4d"], title="Average yield by crop", labels={"average_yield": "Yield (t/ha)", "crop_name": "Crop · फसल"})
        st.plotly_chart(style_figure(fig), use_container_width=True)
    with right:
        yearly = filtered.groupby("year", as_index=False)[TARGET].mean()
        fig = px.line(yearly, x="year", y=TARGET, markers=True, color_discrete_sequence=[PALETTE[0]], title="Average yield trend", labels={TARGET: "Yield (t/ha)", "year": "Year"})
        fig.update_traces(line_width=3)
        st.plotly_chart(style_figure(fig), use_container_width=True)

    tabs = st.tabs(["Records", "Summary statistics", "Data dictionary"])
    with tabs[0]:
        display = filtered.copy()
        display.insert(display.columns.get_loc("crop") + 1, "crop_name_bilingual", display["crop"].map(crop_display_name))
        display.insert(display.columns.get_loc("soil_type") + 1, "soil_name_bilingual", display["soil_type"].map(soil_display_name))
        st.dataframe(display, use_container_width=True, height=440, hide_index=True)
        st.download_button("Download filtered CSV", data=filtered.to_csv(index=False).encode("utf-8"), file_name="filtered_crop_yield_data.csv", mime="text/csv", type="primary")
    with tabs[1]:
        st.dataframe(filtered.describe(include="all").transpose().round(3), use_container_width=True)
    with tabs[2]:
        dictionary = pd.DataFrame(
            [
                ("rainfall_mm", "Climate", "Seasonal rainfall in millimetres"),
                ("avg_temperature_c", "Climate", "Average growing-period temperature"),
                ("soil_ph", "Soil", "Soil acidity/alkalinity index"),
                ("nitrogen_kg_ha", "Soil", "Nitrogen application/availability per hectare"),
                ("area_hectares", "Farm", "Cultivated area"),
                ("irrigation_pct", "Farm", "Share of cultivated area with irrigation"),
                ("previous_production_tonnes", "History", "Previous-period production used as a lag feature"),
                (TARGET, "Target", "Crop yield in tonnes per hectare"),
            ],
            columns=["Field", "Group", "Meaning"],
        )
        st.dataframe(dictionary, use_container_width=True, hide_index=True)
