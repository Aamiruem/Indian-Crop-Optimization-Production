from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.ui import section
from src.visuals import actual_vs_predicted_chart, model_comparison_chart, residual_chart, style_figure


def render(comparison: pd.DataFrame, predictions: pd.DataFrame, importance: pd.DataFrame, metadata: dict[str, object]) -> None:
    section("Model lab", "Evaluation that goes beyond one accuracy number", "Compare algorithms, inspect generalization, study error shape, and review model-agnostic permutation importance.")
    metrics = metadata["metrics"]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("MAE", f"{metrics['MAE']:.4f} t/ha", help="Average absolute prediction error")
    m2.metric("RMSE", f"{metrics['RMSE']:.4f} t/ha", help="Penalizes larger errors more strongly")
    m3.metric("R²", f"{metrics['R2']:.4f}", help="Target variance explained on held-out data")
    m4.metric("MAPE", f"{metrics['MAPE']:.2f}%", help="Scale-normalized absolute percentage error with a small-yield guard")

    tabs = st.tabs(["Compare models", "Fit diagnostics", "Explainability", "Model card"])
    with tabs[0]:
        left, right = st.columns([1.15, .85])
        with left:
            st.plotly_chart(model_comparison_chart(comparison), use_container_width=True)
        with right:
            display = comparison.copy()
            numeric = ["MAE", "RMSE", "R2", "MAPE", "Train_R2", "generalization_gap"]
            display[numeric] = display[numeric].round(4)
            st.dataframe(display, use_container_width=True, hide_index=True)
            st.markdown('<div class="success-note">The deployed model is selected by held-out RMSE. Train R² and the generalization gap are shown to make possible overfitting visible.</div>', unsafe_allow_html=True)

    with tabs[1]:
        st.plotly_chart(actual_vs_predicted_chart(predictions), use_container_width=True)
        left, right = st.columns([1.1, .9])
        with left:
            st.plotly_chart(residual_chart(predictions), use_container_width=True)
        with right:
            fig = px.histogram(predictions, x="residual", nbins=45, marginal="box", color_discrete_sequence=["#1f7a4d"], title="Residual distribution")
            st.plotly_chart(style_figure(fig), use_container_width=True)
        crop_errors = predictions.assign(abs_error=predictions["residual"].abs()).groupby("crop", observed=True).agg(MAE=("abs_error", "mean"), bias=("residual", "mean"), records=("residual", "size")).reset_index().sort_values("MAE", ascending=False)
        st.dataframe(crop_errors.round(4), use_container_width=True, hide_index=True)

    with tabs[2]:
        top = importance.head(14).sort_values("importance")
        fig = px.bar(top, x="importance", y="feature", orientation="h", error_x="importance_std", color="importance", color_continuous_scale=["#eaf4dd", "#1f7a4d"], title="Permutation importance on held-out records", labels={"importance": "Increase in MAE when shuffled", "feature": "Feature"})
        st.plotly_chart(style_figure(fig, 520), use_container_width=True)
        st.caption("Permutation importance measures predictive dependence, not causality. Correlated variables can share or mask importance.")

    with tabs[3]:
        st.markdown(f"""
        ### {metadata['best_model']}

        **Intended use:** academic yield estimation and interactive scenario analysis.

        **Problem type:** supervised regression  
        **Target:** yield in tonnes per hectare  
        **Training rows:** {metadata['training_rows']:,}  
        **Held-out rows:** {metadata['test_rows']:,}  
        **Selection criterion:** lowest held-out RMSE  
        **Model inputs:** climate, soil, crop, farm, geography, year, and historical production features.

        **Known limitations**

        - The bundled dataset is synthetic and reflects designed relationships.
        - Extreme weather, pests, disease, market effects, and remote-sensing signals are not fully represented.
        - Prediction intervals are approximate and are not calibrated uncertainty guarantees.
        - Real deployment needs spatial and time-based validation on authoritative regional data.
        """)
        st.code(f"Trained at: {metadata['trained_at_utc']}\nPython: {metadata['runtime']['python']}\nscikit-learn: {metadata['runtime']['scikit_learn']}", language="text")
