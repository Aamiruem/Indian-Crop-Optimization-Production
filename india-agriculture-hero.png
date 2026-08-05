from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.advisory import current_indian_season, recommend_crops
from src.india_reference import STATE_PROFILES, crop_display_name
from src.ui import section
from src.visuals import style_figure
from src.weather_service import fetch_weather, reference_weather, weather_label, weather_risks


@st.cache_data(ttl=900, show_spinner=False)
def _live_weather(latitude: float, longitude: float) -> dict[str, object]:
    return fetch_weather(latitude, longitude)


def _weather_metric(container, label: str, value: str, help_text: str = "") -> None:
    container.metric(label, value, help=help_text or None)


def render(states: pd.DataFrame) -> None:
    section(
        "Weather intelligence",
        "Live conditions, seven-day outlook, and crop risk signals",
        "Select any Indian state or union territory. The page provides an offline climate baseline immediately and can fetch a current forecast on demand.",
    )
    a, b = st.columns([1, 1])
    state = a.selectbox("State / union territory", states["state"].tolist(), key="weather_state")
    state_row = states.loc[states["state"].eq(state)].iloc[0]
    refresh = b.button("↻ Load live weather & 7-day forecast", type="primary", use_container_width=True)

    weather = reference_weather(STATE_PROFILES[state])
    status = "Reference climate baseline"
    if refresh:
        try:
            weather = _live_weather(float(state_row["latitude"]), float(state_row["longitude"]))
            weather["is_live"] = True
            st.session_state["weather_payload"] = weather
            st.session_state["weather_payload_state"] = state
        except Exception:
            st.warning("The live weather service is currently unreachable. The climate baseline remains available below.")
    elif st.session_state.get("weather_payload_state") == state and "weather_payload" in st.session_state:
        weather = st.session_state["weather_payload"]

    current = weather["current"]
    is_live = bool(weather.get("is_live", False))
    if is_live:
        status = f"Live forecast · {weather.get('timezone', 'local time')}"
    condition, icon = weather_label(current.get("weather_code"))

    st.markdown(
        f"""
        <div class="weather-hero">
          <div class="weather-icon">{icon}</div>
          <div><div class="label">{status}</div><h2>{condition} in {state}</h2><p>{state_row['capital']} · {state_row['agro_climate_zone']}</p></div>
          <div class="weather-temp">{float(current.get('temperature_2m') or 0):.1f}°</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    m1, m2, m3, m4, m5 = st.columns(5)
    _weather_metric(m1, "Feels like", f"{float(current.get('apparent_temperature') or 0):.1f} °C")
    _weather_metric(m2, "Humidity", f"{float(current.get('relative_humidity_2m') or 0):.0f}%")
    _weather_metric(m3, "Precipitation", f"{float(current.get('precipitation') or 0):.1f} mm")
    _weather_metric(m4, "Cloud cover", f"{float(current.get('cloud_cover') or 0):.0f}%")
    _weather_metric(m5, "Wind / gust", f"{float(current.get('wind_speed_10m') or 0):.0f} / {float(current.get('wind_gusts_10m') or 0):.0f} km/h")

    daily = weather.get("daily")
    if is_live and daily:
        forecast = pd.DataFrame(daily)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=forecast["time"], y=forecast["temperature_2m_max"], mode="lines+markers", name="Max °C", line=dict(color="#e38b38", width=3)))
        fig.add_trace(go.Scatter(x=forecast["time"], y=forecast["temperature_2m_min"], mode="lines+markers", name="Min °C", line=dict(color="#2a7f9e", width=3), fill="tonexty", fillcolor="rgba(42,127,158,.10)"))
        fig.add_trace(go.Bar(x=forecast["time"], y=forecast["precipitation_sum"], name="Rain mm", marker_color="rgba(31,122,77,.45)", yaxis="y2"))
        fig.update_layout(title="Seven-day temperature and precipitation outlook", yaxis_title="Temperature (°C)", yaxis2=dict(title="Rain (mm)", overlaying="y", side="right"), barmode="overlay")
        st.plotly_chart(style_figure(fig, 430), use_container_width=True)

    left, right = st.columns([.8, 1.2])
    with left:
        st.markdown("#### Field-risk signals")
        for title, level, guidance in weather_risks(current):
            level_class = level.lower()
            st.markdown(f'<div class="risk-card {level_class}"><span>{level} risk</span><h4>{title}</h4><p>{guidance}</p></div>', unsafe_allow_html=True)
    with right:
        season = current_indian_season()
        suggestions = recommend_crops(
            state,
            season,
            str(STATE_PROFILES[state]["soils"][0]),
            "Medium",
            temperature_c=float(current.get("temperature_2m") or state_row["reference_mean_temperature_c"]),
            annual_rainfall_mm=float(state_row["reference_annual_rainfall_mm"]),
            top_n=7,
        )
        st.markdown(f"#### Weather-aware {season} crop shortlist")
        suggestions["crop_name_bilingual"] = suggestions["crop"].map(crop_display_name)
        st.dataframe(suggestions[["crop_name_bilingual", "crop_group", "suitability_score", "water_need", "optimum_temperature_c", "why"]], hide_index=True, use_container_width=True)
        st.caption("Suitability combines representative state crop coverage, season, soil, water need, and the current/reference temperature. It is a planning aid, not a prescription.")

    st.markdown("#### Nationwide climate baseline")
    baseline = states[["state", "administrative_type", "agro_climate_zone", "reference_annual_rainfall_mm", "reference_mean_temperature_c", "dominant_soils_bilingual", "major_crops_bilingual"]].copy()
    st.dataframe(baseline, hide_index=True, use_container_width=True, height=420)
    st.caption("Live forecast data uses Open-Meteo when requested; reference climate values are bundled academic profiles for offline use.")
