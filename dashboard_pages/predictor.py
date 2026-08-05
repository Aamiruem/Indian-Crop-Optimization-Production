from __future__ import annotations

import io

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.config import MODEL_INPUT_FEATURES, TARGET
from src.india_reference import crop_display_name, soil_display_name
from src.predict import predict_batch, predict_yield
from src.ui import section
from src.visuals import gauge, style_figure


def _defaults(df: pd.DataFrame, crop: str) -> dict[str, float]:
    crop_df = df[df["crop"].eq(crop)]
    medians = crop_df.select_dtypes("number").median()
    return {key: float(value) for key, value in medians.items()}


def _record_from_inputs(df: pd.DataFrame) -> dict[str, object] | None:
    a, b, c, d = st.columns(4)
    crop = a.selectbox("Crop · फसल", sorted(df["crop"].unique()), format_func=crop_display_name)
    season = b.selectbox("Season", sorted(df["season"].unique()))
    state = c.selectbox("State", sorted(df["state"].unique()))
    soil_type = d.selectbox("Soil type · मिट्टी प्रकार", sorted(df["soil_type"].unique()), format_func=soil_display_name)
    defaults = _defaults(df, crop)

    with st.form("yield_prediction_form"):
        st.markdown("#### Climate and field conditions")
        c1, c2, c3, c4 = st.columns(4)
        year = c1.number_input("Year", 2010, 2035, int(defaults.get("year", 2024)))
        area = c2.number_input("Area (hectares)", 0.1, 1_000_000.0, round(defaults.get("area_hectares", 100), 1))
        rainfall = c3.number_input("Rainfall (mm)", 0.0, 5_000.0, round(defaults.get("rainfall_mm", 800), 1))
        temperature = c4.number_input("Temperature (°C)", -5.0, 55.0, round(defaults.get("avg_temperature_c", 25), 1))
        c5, c6, c7, c8 = st.columns(4)
        humidity = c5.slider("Humidity (%)", 0.0, 100.0, round(defaults.get("humidity_pct", 65), 1))
        irrigation = c6.slider("Irrigation coverage (%)", 0.0, 100.0, round(defaults.get("irrigation_pct", 55), 1))
        soil_ph = c7.slider("Soil pH", 3.0, 10.0, round(defaults.get("soil_ph", 6.6), 1), .1)
        previous = c8.number_input("Previous production (t)", 0.0, 50_000_000.0, round(defaults.get("previous_production_tonnes", 300), 1))

        st.markdown("#### Nutrients and management inputs")
        n1, n2, n3, n4, n5 = st.columns(5)
        nitrogen = n1.number_input("Nitrogen (kg/ha)", 0.0, 500.0, round(defaults.get("nitrogen_kg_ha", 85), 1))
        phosphorus = n2.number_input("Phosphorus (kg/ha)", 0.0, 300.0, round(defaults.get("phosphorus_kg_ha", 45), 1))
        potassium = n3.number_input("Potassium (kg/ha)", 0.0, 400.0, round(defaults.get("potassium_kg_ha", 50), 1))
        fertilizer = n4.number_input("Fertilizer (kg/ha)", 0.0, 1_000.0, round(defaults.get("fertilizer_kg_ha", 120), 1))
        pesticide = n5.number_input("Pesticide (kg/ha)", 0.0, 50.0, round(defaults.get("pesticide_kg_ha", 2.5), 1))
        submitted = st.form_submit_button("Predict crop yield", type="primary", use_container_width=True)

    if not submitted:
        return None
    return {
        "state": state,
        "season": season,
        "crop": crop,
        "soil_type": soil_type,
        "year": year,
        "area_hectares": area,
        "rainfall_mm": rainfall,
        "avg_temperature_c": temperature,
        "humidity_pct": humidity,
        "soil_ph": soil_ph,
        "nitrogen_kg_ha": nitrogen,
        "phosphorus_kg_ha": phosphorus,
        "potassium_kg_ha": potassium,
        "irrigation_pct": irrigation,
        "previous_production_tonnes": previous,
        "fertilizer_kg_ha": fertilizer,
        "pesticide_kg_ha": pesticide,
    }


def render(df: pd.DataFrame, model, metadata: dict[str, object]) -> None:
    section("Prediction studio", "Estimate yield and compare management scenarios", "Use a single farm profile or upload a CSV for batch scoring. Inputs must use the same units shown below.")
    tab1, tab2 = st.tabs(["Single prediction", "Batch prediction"])
    with tab1:
        record = _record_from_inputs(df)
        if record is not None:
            prediction = predict_yield(model, record)
            crop_stats = df[df["crop"].eq(record["crop"])][TARGET]
            rmse = float(metadata["metrics"]["RMSE"])
            lower = max(0.0, prediction - 1.64 * rmse)
            upper = prediction + 1.64 * rmse
            g1, g2 = st.columns([.9, 1.1])
            with g1:
                maximum = max(float(crop_stats.quantile(.99)) * 1.25, prediction * 1.35, 1.0)
                st.plotly_chart(gauge(prediction, 0, maximum, f"Predicted {crop_display_name(str(record['crop']))} yield"), use_container_width=True)
            with g2:
                st.markdown(f"""
                <div class="result-box">
                  <div class="label">Model output</div>
                  <div class="result-number">{prediction:.2f} t/ha</div>
                  <p><b>Estimated production:</b> {prediction * float(record['area_hectares']):,.1f} tonnes</p>
                  <p><b>Approximate 90% error band:</b> {lower:.2f}–{upper:.2f} t/ha</p>
                  <p class="mini-note">The error band uses overall test RMSE and is a communication aid, not a calibrated confidence interval.</p>
                </div>
                """, unsafe_allow_html=True)
            median = float(crop_stats.median())
            comparison = (prediction / median - 1) * 100 if median else 0
            st.info(f"This estimate is {abs(comparison):.1f}% {'above' if comparison >= 0 else 'below'} the validated dataset median for {crop_display_name(str(record['crop']))} ({median:.2f} t/ha).")

            scenarios = []
            for label, rain_multiplier, irrigation_change, nutrient_change in [
                ("Current inputs", 1.00, 0, 0),
                ("Drier season", .80, 0, 0),
                ("Improved irrigation", 1.00, 15, 0),
                ("Balanced inputs", 1.00, 8, 10),
            ]:
                scenario = record.copy()
                scenario["rainfall_mm"] = float(record["rainfall_mm"]) * rain_multiplier
                scenario["irrigation_pct"] = min(100.0, float(record["irrigation_pct"]) + irrigation_change)
                for key in ["nitrogen_kg_ha", "phosphorus_kg_ha", "potassium_kg_ha"]:
                    scenario[key] = float(record[key]) * (1 + nutrient_change / 100)
                scenarios.append({"scenario": label, "predicted_yield": predict_yield(model, scenario)})
            scenario_df = pd.DataFrame(scenarios)
            fig = go.Figure(go.Bar(x=scenario_df["scenario"], y=scenario_df["predicted_yield"], marker_color=["#1f7a4d", "#d46a58", "#2a7f9e", "#a7d948"], text=scenario_df["predicted_yield"].map(lambda value: f"{value:.2f}"), textposition="outside"))
            fig.update_layout(title="What-if scenario comparison", yaxis_title="Predicted yield (t/ha)")
            st.plotly_chart(style_figure(fig), use_container_width=True)

    with tab2:
        st.markdown("Upload a CSV containing the model-input columns. Download the template to preserve names and units.")
        template = df[MODEL_INPUT_FEATURES].head(5)
        st.download_button("Download batch template", template.to_csv(index=False).encode("utf-8"), "crop_yield_batch_template.csv", "text/csv")
        upload = st.file_uploader("Upload crop records", type="csv")
        if upload is not None:
            try:
                batch = pd.read_csv(io.BytesIO(upload.getvalue()))
                result = predict_batch(model, batch)
                st.success(f"Scored {len(result):,} records.")
                st.dataframe(result, use_container_width=True, hide_index=True)
                st.download_button("Download predictions", result.to_csv(index=False).encode("utf-8"), "crop_yield_predictions.csv", "text/csv", type="primary")
            except Exception as exc:
                st.error(str(exc))
