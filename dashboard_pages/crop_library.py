from __future__ import annotations

import pandas as pd
import streamlit as st

from src.config import ROOT_DIR
from src.india_reference import crop_display_name, soil_display_name
from src.ui import section


def render(crops: pd.DataFrame, soils: pd.DataFrame) -> None:
    section(
        "Visual crop intelligence · दृश्य फसल जानकारी",
        "India crop image library · भारत फसल चित्र संग्रह",
        "Recognize every crop in the project using an optimized image, English–Hindi name, growing season, water need, and suitable soil guidance.",
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Crop images · फसल चित्र", f"{len(crops)}")
    m2.metric("Crop groups · फसल समूह", f"{crops['crop_group'].nunique()}")
    m3.metric("Soil types · मिट्टी प्रकार", f"{len(soils)}")
    m4.metric("Languages · भाषाएँ", "English + हिंदी")

    with st.container(border=True):
        f1, f2, f3, f4 = st.columns([1.25, 1, 1, 1])
        search = f1.text_input(
            "Search crop · फसल खोजें",
            placeholder="Rice, धान, mango, आम…",
            key="crop_library_search",
        )
        group = f2.selectbox(
            "Crop group · फसल समूह",
            ["All groups"] + sorted(crops["crop_group"].unique().tolist()),
        )
        season = f3.selectbox(
            "Season · मौसम",
            ["All seasons", "Kharif", "Rabi", "Zaid", "Whole Year", "Perennial"],
        )
        soil_options = soils["soil_type"].tolist()
        soil = f4.selectbox(
            "Soil · मिट्टी",
            ["All soils"] + soil_options,
            format_func=lambda value: "All soils · सभी मिट्टियाँ" if value == "All soils" else soil_display_name(value),
        )

    view = crops.copy()
    if search:
        text = view[["crop", "crop_hindi", "crop_group"]].fillna("").agg(" ".join, axis=1).str.casefold()
        view = view[text.str.contains(search.casefold(), regex=False)]
    if group != "All groups":
        view = view[view["crop_group"].eq(group)]
    if season != "All seasons":
        view = view[view["typical_seasons"].str.contains(season, regex=False)]
    if soil != "All soils":
        view = view[view["suitable_soils"].str.contains(soil, regex=False)]

    st.markdown(
        f'<div class="catalog-result"><b>{len(view)} crop images shown</b><span>{len(view)} फसल चित्र दिखाए गए</span></div>',
        unsafe_allow_html=True,
    )
    if view.empty:
        st.warning("No crop matches these filters · इन फ़िल्टरों से कोई फसल नहीं मिली।")
        return

    rows = view.sort_values(["crop_group", "crop"]).to_dict("records")
    for start in range(0, len(rows), 4):
        columns = st.columns(4)
        for column, crop in zip(columns, rows[start : start + 4]):
            with column:
                with st.container(border=True):
                    image_path = ROOT_DIR / str(crop["image_file"])
                    if image_path.exists():
                        st.image(str(image_path), use_container_width=True)
                    soil_names = " · ".join(soil_display_name(item) for item in str(crop["suitable_soils"]).split(" | "))
                    st.markdown(
                        f"""
                        <div class="crop-card-copy">
                          <span>{crop['crop_group']}</span>
                          <h3>{crop['crop']}</h3>
                          <h4>{crop['crop_hindi']}</h4>
                          <p><b>Season · मौसम:</b> {str(crop['typical_seasons']).replace(' | ', ' · ')}</p>
                          <p><b>Soil · मिट्टी:</b> {soil_names}</p>
                          <div class="crop-card-meta"><span>{crop['water_need']} water</span><span>{crop['optimum_temperature_c']:.0f} °C</span><span>{crop['optimum_rainfall_mm']:.0f} mm</span></div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    st.caption(
        "Images are educational visual references generated for this academic system. Crop selection still requires local agronomic validation · चित्र शैक्षणिक पहचान के लिए हैं; स्थानीय कृषि सलाह आवश्यक है।"
    )

