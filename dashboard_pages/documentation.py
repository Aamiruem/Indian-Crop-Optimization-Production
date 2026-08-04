from __future__ import annotations

import pandas as pd
import streamlit as st

from src.config import ROOT_DIR
from src.ui import card, section


def render(metadata: dict[str, object]) -> None:
    section("Project documentation", "A–Z implementation and author profile", "Everything needed to understand, run, test, extend, and present this completed academic major project.")

    tabs = st.tabs(["Case study", "Architecture", "Technology", "Run & deploy", "About author"])
    with tabs[0]:
        st.markdown("""
        ### Agricultural Production & Crop Yield Prediction System

        This end-to-end machine-learning system estimates crop yield from soil conditions, weather patterns, geography, crop type, farm-management inputs, and previous production records. Its goal is to convert disconnected agricultural attributes into understandable planning evidence.

        **Problem statement**  
        Agricultural yield planning is complex because crop performance reflects interacting climate, soil, farm, seasonal, and historical factors.

        **Solution delivered**  
        A reproducible pipeline that generates or accepts structured data, validates its quality, engineers non-leaking features, compares regression algorithms, stores evaluation artifacts, serves single and batch predictions, and provides a transparent crop-rotation planning view.

        **Completed features**

        - Raw-data generator with controlled missing values, duplicates, invalid values, and outliers.
        - Validation, grouped imputation, robust winsorization, and processed-data export.
        - Feature engineering for climate stress, water availability, nutrients, history, input intensity, and crop–season interaction.
        - Ridge, Gradient Boosting, Random Forest, and Extra Trees model comparison.
        - Held-out MAE, RMSE, R², MAPE, train–test generalization gap, residual analysis, and permutation importance.
        - Interactive EDA, transformation lab, prediction form, batch scoring, scenario comparison, and rotation planner.
        - Model card, data dictionary, notebook, tests, Docker setup, Render configuration, and Streamlit configuration.
        """)
    with tabs[1]:
        st.code("""
Raw / uploaded agricultural records
              │
              ▼
Schema + quality validation ──► quality report
              │
              ▼
Impute + de-duplicate + cap outliers ──► processed CSV
              │
              ▼
Leakage-safe agricultural feature engineering
              │
              ▼
Encode categories + robust scale numbers
              │
              ▼
Train / compare 4 regressors ──► metrics + diagnostics
              │
              ▼
Best saved pipeline ──► Streamlit prediction + batch scoring
        """, language="text")
        st.markdown("**Repository map**")
        tree = pd.DataFrame([
            ("app.py", "Dashboard entry point and navigation"),
            ("src/", "Data generation, validation, features, models, prediction, rotation, and UI helpers"),
            ("dashboard_pages/", "Nine interactive dashboard experiences"),
            ("data/raw/", "Synthetic raw data with controlled quality issues"),
            ("data/processed/", "Validated model-ready records"),
            ("models/", "Serialized pipeline, comparisons, predictions, metadata, and importance"),
            ("notebooks/", "Runnable academic workflow notebook"),
            ("reports/", "Model card and data dictionary"),
            ("scripts/", "Bootstrap, training, and verification commands"),
            ("tests/", "Automated data, feature, model, and rotation checks"),
        ], columns=["Path", "Purpose"])
        st.dataframe(tree, use_container_width=True, hide_index=True)
    with tabs[2]:
        cols = st.columns(3)
        groups = [
            ("Core", "Python · NumPy · Pandas · joblib"),
            ("Machine learning", "Scikit-learn · Ridge · Gradient Boosting · Random Forest · Extra Trees"),
            ("Neural extension", "TensorFlow · Keras · optional advanced requirements"),
            ("Visualization", "Plotly · Matplotlib · Seaborn"),
            ("Application", "Streamlit · responsive CSS · CSV export"),
            ("Engineering", "pytest · Docker · Render blueprint · reproducible seeds"),
        ]
        for index, (title, copy) in enumerate(groups):
            with cols[index % 3]:
                card("●", title, copy)
    with tabs[3]:
        st.markdown("#### Run locally")
        st.code("""python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/bootstrap.py
streamlit run app.py""", language="bash")
        st.markdown("#### Retrain and verify")
        st.code("""python scripts/train_models.py
python scripts/train_neural_network.py  # optional TensorFlow/Keras experiment
python scripts/verify_project.py
pytest -q""", language="bash")
        st.markdown("#### Deploy")
        st.write("For Streamlit Community Cloud, set **app.py** as the entry point. For Render, the included blueprint uses the Streamlit server command and dynamic port binding.")
    with tabs[4]:
        st.markdown("""
        ### Aamir Husain Azad
        **AI/ML Engineer · Data Analytics · Python**

        B.Tech in Computer Science and Engineering with a specialization in Artificial Intelligence and Machine Learning from the University of Engineering and Management, Jaipur (2020–2024).

        Core skills include Python, machine learning, SQL, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, TensorFlow/Keras fundamentals, data preprocessing, exploratory data analysis, feature engineering, model evaluation, FastAPI, Streamlit, Power BI, and Excel.
        """)
        c1, c2, c3 = st.columns(3)
        c1.link_button("GitHub profile", "https://github.com/Aamiruem", use_container_width=True)
        c2.link_button("AI/ML portfolio", "https://aamir-ai-ml-portfolio.aamirhussainazad786.chatgpt.site", use_container_width=True)
        c3.link_button("Mental Health ML app", "https://mansik-santulan-scores-1.onrender.com", use_container_width=True)
        st.caption(f"Current artifact: {metadata['best_model']} · trained on {metadata['data_rows_validated']:,} validated synthetic records.")
