from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_pipeline import quality_report
from src.features import AgriculturalFeatureEngineer
from src.ui import section
from src.visuals import style_figure


def render(raw: pd.DataFrame, clean: pd.DataFrame, metadata: dict[str, object]) -> None:
    section("Transformation lab", "See what changed between raw and model-ready data", "The quality pipeline makes validation decisions visible instead of hiding them inside the model notebook.")
    before = quality_report(raw)
    after = quality_report(clean)
    b1, b2, b3, b4 = st.columns(4)
    b1.metric("Raw rows", f"{before['rows']:,}", delta=f"{after['rows'] - before['rows']:,} after cleaning")
    b2.metric("Missing cells", f"{before['missing_cells']:,}", delta=f"-{before['missing_cells'] - after['missing_cells']:,}", delta_color="normal")
    b3.metric("Duplicates", f"{before['duplicate_rows']:,}", delta=f"-{before['duplicate_rows'] - after['duplicate_rows']:,}")
    b4.metric("Completeness", f"{after['completeness_pct']:.2f}%", delta=f"+{after['completeness_pct'] - before['completeness_pct']:.2f} pp")

    tab1, tab2, tab3 = st.tabs(["Quality actions", "Before vs after", "Engineered features"])
    with tab1:
        steps = [
            ("01", "Schema and range validation", "Numeric fields are coerced safely; impossible area, pH, humidity, and target values become missing for controlled treatment."),
            ("02", "Duplicate control", "Repeated records are removed using business columns rather than relying on a generated record ID."),
            ("03", "Grouped imputation", "Numeric gaps use crop-and-season medians; categorical gaps use the most frequent valid category."),
            ("04", "Robust outlier treatment", "Continuous input fields are winsorized at the 1st and 99th percentiles; the target is never silently clipped."),
            ("05", "Leakage guard", "Current production is not used as a predictor because production divided by area directly defines yield."),
        ]
        for number, title, copy in steps:
            st.markdown(f'<div class="step-card" style="height:auto;margin-bottom:.6rem"><span class="step-number">{number}</span><h3>{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)
        actions = metadata["cleaning_report"]["actions"]
        if actions:
            st.markdown("**Recorded actions from this run**")
            for action in actions:
                st.write(f"✓ {action}")

    with tab2:
        feature = st.selectbox("Compare a continuous feature", ["rainfall_mm", "fertilizer_kg_ha", "area_hectares", "soil_ph", "irrigation_pct"])
        combined = pd.concat([
            raw[[feature]].assign(stage="Raw"),
            clean[[feature]].assign(stage="Validated"),
        ], ignore_index=True)
        fig = px.box(combined, x="stage", y=feature, color="stage", points="outliers", color_discrete_map={"Raw": "#d46a58", "Validated": "#1f7a4d"}, title=f"{feature.replace('_', ' ').title()} · raw vs validated")
        st.plotly_chart(style_figure(fig, 470), use_container_width=True)
        missing = raw.isna().sum().sort_values(ascending=False).head(12).reset_index()
        missing.columns = ["feature", "missing"]
        fig = px.bar(missing, x="missing", y="feature", orientation="h", color="missing", color_continuous_scale=["#f8dfbe", "#d46a58"], title="Missing values detected in raw data")
        st.plotly_chart(style_figure(fig), use_container_width=True)

    with tab3:
        sample = clean[["state", "season", "crop", "soil_type", "year", "area_hectares", "rainfall_mm", "avg_temperature_c", "humidity_pct", "soil_ph", "nitrogen_kg_ha", "phosphorus_kg_ha", "potassium_kg_ha", "irrigation_pct", "previous_production_tonnes", "fertilizer_kg_ha", "pesticide_kg_ha"]].head(8)
        engineered = AgriculturalFeatureEngineer().transform(sample)
        new_columns = [column for column in engineered.columns if column not in sample.columns]
        st.dataframe(engineered[new_columns].round(3), use_container_width=True, hide_index=True)
        st.markdown("""
        - **Nutrient index:** weighted N-P-K availability.
        - **Water availability:** combines seasonal rainfall and irrigation coverage.
        - **Climate stress:** captures temperature deviation under lower humidity.
        - **History yield proxy:** previous production normalized by present cultivated area.
        - **Input intensity:** combines fertilizer and pesticide use into a scenario signal.
        - **Crop–season interaction:** lets the encoder learn crop suitability by growing period.
        """)
