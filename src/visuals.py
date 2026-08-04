from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


GREEN_SCALE = ["#eaf4dd", "#a7d948", "#36a268", "#145a39"]
PALETTE = ["#1f7a4d", "#a7d948", "#f2b84b", "#2a7f9e", "#8165a8", "#d46a58"]


def style_figure(fig: go.Figure, height: int = 410) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=18, r=18, t=55, b=18),
        font=dict(family="DM Sans, sans-serif", color="#263a31"),
        title_font=dict(family="Manrope, sans-serif", size=18, color="#10251c"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,.75)",
        legend_title_text="",
        hoverlabel=dict(bgcolor="white", font_size=12),
    )
    fig.update_xaxes(gridcolor="#e7eee8", zerolinecolor="#dce6de")
    fig.update_yaxes(gridcolor="#e7eee8", zerolinecolor="#dce6de")
    return fig


def model_comparison_chart(comparison: pd.DataFrame) -> go.Figure:
    ordered = comparison.sort_values("RMSE", ascending=True)
    fig = px.bar(
        ordered,
        x="RMSE",
        y="model",
        orientation="h",
        color="R2",
        color_continuous_scale=GREEN_SCALE,
        text=ordered["RMSE"].map(lambda value: f"{value:.3f}"),
        title="Model comparison · lower RMSE is better",
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    return style_figure(fig)


def actual_vs_predicted_chart(predictions: pd.DataFrame) -> go.Figure:
    fig = px.scatter(
        predictions,
        x="actual_yield",
        y="predicted_yield",
        color="crop",
        opacity=0.62,
        color_discrete_sequence=PALETTE,
        hover_data=["state", "season"],
        title="Actual vs predicted yield",
        labels={"actual_yield": "Actual yield (t/ha)", "predicted_yield": "Predicted yield (t/ha)"},
    )
    minimum = float(min(predictions["actual_yield"].min(), predictions["predicted_yield"].min()))
    maximum = float(max(predictions["actual_yield"].max(), predictions["predicted_yield"].max()))
    fig.add_trace(go.Scatter(x=[minimum, maximum], y=[minimum, maximum], mode="lines", name="Perfect fit", line=dict(color="#10251c", dash="dash")))
    return style_figure(fig, 470)


def residual_chart(predictions: pd.DataFrame) -> go.Figure:
    fig = px.scatter(
        predictions,
        x="predicted_yield",
        y="residual",
        color="crop",
        opacity=0.58,
        color_discrete_sequence=PALETTE,
        title="Residual diagnostic",
        labels={"predicted_yield": "Predicted yield (t/ha)", "residual": "Actual − predicted"},
    )
    fig.add_hline(y=0, line_dash="dash", line_color="#10251c")
    return style_figure(fig)


def correlation_heatmap(df: pd.DataFrame, columns: list[str]) -> go.Figure:
    corr = df[columns].corr(numeric_only=True)
    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale=["#9c4338", "#f7f5ed", "#1f7a4d"],
        zmin=-1,
        zmax=1,
        aspect="auto",
        title="Feature correlation matrix",
    )
    return style_figure(fig, 560)


def gauge(value: float, minimum: float, maximum: float, title: str) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": " t/ha", "font": {"size": 34, "color": "#145a39"}},
            title={"text": title, "font": {"size": 15}},
            gauge={
                "axis": {"range": [minimum, maximum]},
                "bar": {"color": "#1f7a4d"},
                "steps": [
                    {"range": [minimum, minimum + (maximum - minimum) * .35], "color": "#f8dfbe"},
                    {"range": [minimum + (maximum - minimum) * .35, minimum + (maximum - minimum) * .70], "color": "#e6efc7"},
                    {"range": [minimum + (maximum - minimum) * .70, maximum], "color": "#b8dfa9"},
                ],
            },
        )
    )
    return style_figure(fig, 310)
