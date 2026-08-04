from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from src.rotation import recommend_rotation
from src.ui import section
from src.visuals import style_figure


def render(df: pd.DataFrame) -> None:
    section("Crop rotation", "Rule-assisted rotation planning", "Explore complementary crop sequences using season and soil compatibility. This planning aid is separate from the yield model.")
    a, b, c = st.columns(3)
    previous_crop = a.selectbox("Previous crop", sorted(df["crop"].unique()))
    next_season = b.selectbox("Next season", sorted(df["season"].unique()))
    soil_type = c.selectbox("Soil type", sorted(df["soil_type"].unique()))

    recommendations = recommend_rotation(previous_crop, next_season, soil_type)
    for idx, row in recommendations.iterrows():
        score = int(row["rotation_score"])
        st.markdown(
            f"""
            <div class="info-card" style="height:auto;margin-bottom:.7rem">
              <span class="label">Option {idx + 1} · score {score}/100</span>
              <h3>{previous_crop} → {row['recommended_crop']}</h3>
              <p><b>Suggested season:</b> {row['next_season']} &nbsp;·&nbsp; <b>Preferred soil:</b> {row['preferred_soil']}</p>
              <p>{row['reason']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    fig = px.bar(recommendations.sort_values("rotation_score"), x="rotation_score", y="recommended_crop", orientation="h", color="rotation_score", color_continuous_scale=["#eaf4dd", "#1f7a4d"], text="rotation_score", title="Rotation suitability score", labels={"rotation_score": "Score / 100", "recommended_crop": "Next crop"})
    st.plotly_chart(style_figure(fig), use_container_width=True)
    st.markdown('<div class="warning-note">Rotation suggestions are transparent academic rules, not agronomic prescriptions. Confirm crop choice with local soil tests, water availability, disease history, market conditions, and qualified agricultural guidance.</div>', unsafe_allow_html=True)
