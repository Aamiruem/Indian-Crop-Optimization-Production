from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.config import ROOT_DIR


def inject_styles() -> None:
    css = (ROOT_DIR / "assets" / "styles.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def topbar() -> None:
    st.markdown(
        """
        <div class="topbar">
          <div><span class="status-dot"></span><span class="topbar-name">Aamir Husain Azad</span></div>
          <div class="topbar-meta">AI/ML Major Project&nbsp;&nbsp;·&nbsp;&nbsp;Agriculture Intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def hero() -> None:
    chips = "".join(
        f'<span class="chip">{item}</span>'
        for item in ["Python", "Pandas", "Scikit-learn", "Ensemble ML", "Plotly", "Streamlit", "Decision Support"]
    )
    st.markdown(
        f"""
        <section class="hero">
          <div class="hero-kicker">Major project · Completed · Advanced ML</div>
          <h1>Agricultural Production & Crop Yield Prediction System</h1>
          <p>An end-to-end machine-learning case study that turns climate, soil, crop, farm, and historical production data into explainable yield estimates, model evidence, and planning insights.</p>
          <div class="chip-row">{chips}</div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def section(kicker: str, title: str, copy: str = "") -> None:
    st.markdown(
        f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div><div class="section-copy">{copy}</div>',
        unsafe_allow_html=True,
    )


def card(icon: str, title: str, copy: str, label: str | None = None) -> None:
    label_html = f'<span class="label">{label}</span>' if label else ""
    st.markdown(
        f'<div class="info-card"><div class="card-icon">{icon}</div>{label_html}<h3>{title}</h3><p>{copy}</p></div>',
        unsafe_allow_html=True,
    )


def footer() -> None:
    st.markdown(
        """
        <div class="footer">
          <span>Designed and developed by Aamir Husain Azad · B.Tech CSE (AI & ML)</span>
          <span>Academic decision-support demo · Verify with authoritative local data before real-world use</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sidebar_brand() -> None:
    st.sidebar.image(str(ROOT_DIR / "assets" / "leaf-mark.svg"), width=64)
    st.sidebar.markdown("### Crop Intelligence")
    st.sidebar.caption("Yield prediction · evaluation · rotation planning")
