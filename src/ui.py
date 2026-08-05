# from __future__ import annotations

# import streamlit as st

# from src.config import ROOT_DIR


# def inject_styles() -> None:
#     css = (ROOT_DIR / "assets" / "styles.css").read_text(encoding="utf-8")
#     st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# def navigate_to(page: str) -> None:
#     """Update navigation before Streamlit reruns, preventing delayed/double clicks."""
#     st.session_state["active_page"] = page


# def topbar(metadata: dict[str, object] | None = None, current_page: str = "Overview") -> None:
#     model = str(metadata.get("best_model", "ML pipeline")) if metadata else "ML pipeline"
#     st.markdown(
#         f"""
#         <div class="topbar">
#           <div class="topbar-owner">
#             <span class="status-dot"></span>
#             <span><b class="topbar-name">Aamir Husain Azad</b><small>AI/ML Engineer · Project Author</small></span>
#           </div>
#           <div class="topbar-intelligence"><span>🇮🇳 36 regions</span><span>🌾 45 crops</span><span>🌦 Live weather</span><span>🧠 {model}</span></div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )
#     st.markdown(
#         f'<div class="quick-nav-label"><span>QUICK INTELLIGENCE · त्वरित नेविगेशन</span><b>{current_page}</b></div>',
#         unsafe_allow_html=True,
#     )
#     columns = st.columns(6)
#     actions = [
#         ("⌂ Overview", "Overview"),
#         ("▧ Crop Images", "Crop Image Library"),
#         ("◉ India Atlas", "India Crop Atlas"),
#         ("☁ Weather", "Weather Intelligence"),
#         ("✦ Advisor", "Seasonal Advisor"),
#         ("◎ Project Hub", "Project Hub"),
#     ]
#     for column, (label, page) in zip(columns, actions):
#         column.button(
#             label,
#             key=f"quick_{page}",
#             use_container_width=True,
#             type="primary" if current_page == page else "secondary",
#             on_click=navigate_to,
#             args=(page,),
#         )


# def hero() -> None:
#     image_path = ROOT_DIR / "assets" / "images" / "india-agriculture-hero.png"
#     chips = "".join(
#         f'<span class="chip">{item}</span>'
#         for item in ["All India", "45 crop images", "English + हिंदी", "11 soil types", "Live weather", "Ensemble ML", "Seasonal AI", "Streamlit"]
#     )
#     left, right = st.columns([1.05, .95], gap="large")
#     with left:
#         st.markdown(
#             f"""
#             <div class="hero-copy">
#               <div class="hero-kicker">Advanced major project · Nationwide agriculture intelligence</div>
#               <h1>India Crop Yield & Seasonal Intelligence System</h1>
#               <p>One end-to-end AI/ML workspace for yield prediction, all-state crop exploration, weather-aware field signals, soil guidance, seasonal crop ranking, model evidence, and transparent decision support.</p>
#               <div class="chip-row">{chips}</div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )
#     with right:
#         if image_path.exists():
#             st.image(str(image_path), use_container_width=True)


# def section(kicker: str, title: str, copy: str = "") -> None:
#     st.markdown(
#         f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div><div class="section-copy">{copy}</div>',
#         unsafe_allow_html=True,
#     )


# def card(icon: str, title: str, copy: str, label: str | None = None) -> None:
#     label_html = f'<span class="label">{label}</span>' if label else ""
#     st.markdown(
#         f'<div class="info-card"><div class="card-icon">{icon}</div>{label_html}<h3>{title}</h3><p>{copy}</p></div>',
#         unsafe_allow_html=True,
#     )


# def footer() -> None:
#     st.markdown(
#         """
#         <div class="footer">
#           <span>Designed and developed by Aamir Husain Azad · B.Tech CSE (AI & ML)</span>
#           <span>Academic decision-support demo · Verify with authoritative local data before real-world use</span>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )


# def sidebar_brand() -> None:
#     st.sidebar.image(str(ROOT_DIR / "assets" / "leaf-mark.svg"), width=64)
#     st.sidebar.markdown("### Bharat Crop Intelligence")
#     st.sidebar.caption("Yield · weather · soil · season · nationwide insights")
#     st.sidebar.markdown('<div class="sidebar-author"><small>PROJECT AUTHOR</small><b>Aamir Husain Azad</b><span>AI/ML Engineer</span></div>', unsafe_allow_html=True)
#     st.sidebar.markdown('<div class="sidebar-coverage"><b>INDIA COVERAGE</b><span>28 states · 8 UTs</span><span>45 crop profiles</span><span>11 soil systems</span></div>', unsafe_allow_html=True)









from __future__ import annotations

import streamlit as st

from src.config import ROOT_DIR


def inject_styles() -> None:
    css = (ROOT_DIR / "assets" / "styles.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def navigate_to(page: str) -> None:
    """Update navigation before Streamlit reruns, preventing delayed/double clicks."""
    st.session_state["active_page"] = page


def topbar(metadata: dict[str, object] | None = None, current_page: str = "Overview") -> None:
    model = str(metadata.get("best_model", "ML pipeline")) if metadata else "ML pipeline"
    logo_path = ROOT_DIR / "assets" / "leaf-mark.svg"
    logo_markup = logo_path.read_text(encoding="utf-8") if logo_path.exists() else "🌾"
    st.markdown(
        f"""
        <div class="topbar">
          <div class="topbar-brand">
            <div class="topbar-logo" title="Bharat Crop Intelligence agriculture logo">{logo_markup}</div>
            <div class="topbar-owner">
              <span class="topbar-eyebrow"><i class="status-dot"></i> AGRICULTURAL AI/ML · MAJOR PROJECT</span>
              <div class="topbar-identity">
                <b class="topbar-name">Aamir Husain Azad</b>
                <span class="topbar-role">AI/ML Engineer · Project Author</span>
              </div>
              <small>India Crop Yield &amp; Seasonal Intelligence System</small>
            </div>
          </div>
          <div class="topbar-intelligence">
            <span>🇮🇳 India · 36 regions</span>
            <span>🌾 45 crops</span>
            <span>🌦 Live weather</span>
            <span>🧠 {model}</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="quick-nav-label"><span>QUICK INTELLIGENCE · त्वरित नेविगेशन</span><b>{current_page}</b></div>',
        unsafe_allow_html=True,
    )
    columns = st.columns(6)
    actions = [
        ("⌂ Overview", "Overview"),
        ("▧ Crop Images", "Crop Image Library"),
        ("◉ India Atlas", "India Crop Atlas"),
        ("☁ Weather", "Weather Intelligence"),
        ("✦ Advisor", "Seasonal Advisor"),
        ("◎ Project Hub", "Project Hub"),
    ]
    for column, (label, page) in zip(columns, actions):
        column.button(
            label,
            key=f"quick_{page}",
            use_container_width=True,
            type="primary" if current_page == page else "secondary",
            on_click=navigate_to,
            args=(page,),
        )


def hero() -> None:
    image_path = ROOT_DIR / "assets" / "images" / "india-agriculture-hero.png"
    chips = "".join(
        f'<span class="chip">{item}</span>'
        for item in ["All India", "45 crop images", "English + हिंदी", "11 soil types", "Live weather", "Ensemble ML", "Seasonal AI", "Streamlit"]
    )
    left, right = st.columns([1.05, .95], gap="large")
    with left:
        st.markdown(
            f"""
            <div class="hero-copy">
              <div class="hero-kicker">Advanced major project · Nationwide agriculture intelligence</div>
              <h1>India Crop Yield & Seasonal Intelligence System</h1>
              <p>One end-to-end AI/ML workspace for yield prediction, all-state crop exploration, weather-aware field signals, soil guidance, seasonal crop ranking, model evidence, and transparent decision support.</p>
              <div class="chip-row">{chips}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        if image_path.exists():
            st.image(str(image_path), use_container_width=True)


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
    st.sidebar.markdown("### Bharat Crop Intelligence")
    st.sidebar.caption("Yield · weather · soil · season · nationwide insights")
    st.sidebar.markdown('<div class="sidebar-author"><small>PROJECT AUTHOR</small><b>Aamir Husain Azad</b><span>AI/ML Engineer</span></div>', unsafe_allow_html=True)
    st.sidebar.markdown('<div class="sidebar-coverage"><b>INDIA COVERAGE</b><span>28 states · 8 UTs</span><span>45 crop profiles</span><span>11 soil systems</span></div>', unsafe_allow_html=True)
