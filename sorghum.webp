from __future__ import annotations

import pandas as pd
import streamlit as st

from src.ui import card, section


def render(metadata: dict[str, object], states: pd.DataFrame, crops: pd.DataFrame, soils: pd.DataFrame) -> None:
    st.markdown(
        """
        <div class="doc-banner">
          <span class="label">Complete academic major project</span>
          <h2>Implementation & Author Profile</h2>
          <p>Everything needed to understand, run, test, extend, deploy, and present the India Crop Yield & Seasonal Intelligence System.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    section("Project hub", "Clear documentation for every audience", "Use the designed sections below for interview explanation, technical review, local setup, deployment, and portfolio presentation.")

    tabs = st.tabs(["Case study", "Architecture", "Technology", "Run & deploy", "About author"])
    with tabs[0]:
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Coverage", f"{states['state'].nunique()} regions", "28 states + 8 UTs")
        k2.metric("Crop profiles", f"{crops['crop'].nunique()}", f"{crops['crop_group'].nunique()} crop groups")
        k3.metric("Soil systems", f"{soils['soil_type'].nunique()}")
        k4.metric("Model evidence", f"R² {metadata['metrics']['R2']:.3f}", str(metadata["best_model"]))

        st.markdown(
            """
            <div class="doc-grid">
              <div class="doc-card"><strong>01 · Problem</strong><span>Agricultural planning becomes difficult when weather, soil, crop, season, farm inputs, geography, and production history are analysed separately.</span></div>
              <div class="doc-card"><strong>02 · Solution</strong><span>A reusable AI/ML pipeline joins national reference coverage, 45 crop visuals, Hindi–English names, validated model data, live weather, seasonal scoring, yield prediction, and explainable evaluation.</span></div>
              <div class="doc-card"><strong>03 · Users</strong><span>Students, interviewers, analysts, researchers, agricultural planners, and portfolio reviewers who need a clear demonstration of end-to-end ML engineering.</span></div>
              <div class="doc-card"><strong>04 · Decision outputs</strong><span>Visual crop identification, yield estimate, bilingual state crop/soil profile, weather-risk signals, crop/soil shortlist, rotation options, model diagnostics, downloadable data, and batch predictions.</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("#### What is implemented")
        features = [
            ("Bilingual visual crop library", "Forty-five optimized crop images with English–Hindi names, searchable group/season/soil filters, and crop-specific water and climate guidance."),
            ("Nationwide reference intelligence", "All states and union territories with capitals, coordinates, agro-climate zones, representative districts, soils, crops, rainfall, and temperature."),
            ("Advanced data quality", "Missing-value detection, range rules, duplicate removal, grouped imputation, input winsorization, completeness tracking, and leakage protection."),
            ("Agricultural feature engineering", "Nutrient index, water availability, climate stress, soil-pH distance, history proxy, input intensity, crop–season interaction, and technology trend."),
            ("Model comparison", "Ridge, Gradient Boosting, Random Forest, and Extra Trees compared using held-out MAE, RMSE, R², MAPE, and generalization gap."),
            ("Interactive decision support", "India atlas, live weather option, seasonal crop scoring, soil guidance, single and batch prediction, scenarios, EDA, residuals, and rotation planning."),
            ("Engineering handoff", "Notebook, model card, data dictionary, tests, Dockerfile, Render blueprint, Streamlit theme, CI workflow, and reproducible generation scripts."),
        ]
        cols = st.columns(3)
        for index, (title, copy) in enumerate(features):
            with cols[index % 3]:
                card("✓", title, copy)
        st.info("The bundled dataset and reference profiles are synthetic/representative academic assets. Real farm decisions require authoritative local datasets, soil tests, weather observations, agronomic validation, and monitoring.")

    with tabs[1]:
        st.markdown("#### End-to-end architecture")
        st.markdown(
            """
            <div class="architecture-flow">
              <div><b>1 · Sources</b><span>Synthetic transactions · India reference profiles · optional live weather · batch CSV</span></div>
              <div><b>2 · Data layer</b><span>Validation · imputation · de-duplication · outlier control · processed exports</span></div>
              <div><b>3 · Intelligence</b><span>Feature engineering · model comparison · seasonal scoring · weather risk rules</span></div>
              <div><b>4 · Experience</b><span>Streamlit navigation · Plotly evidence · downloads · model card · deployment</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("#### Repository responsibilities")
        tree = pd.DataFrame(
            [
                ("app.py", "Application bootstrap, cached assets, nationwide navigation, and page routing"),
                ("src/india_reference.py", "All-state/UT, crop, soil, climate, and reference catalogue definitions"),
                ("src/data_generation.py", "Nationwide synthetic data generation and controlled quality issues"),
                ("src/data_pipeline.py", "Validation, de-duplication, imputation, winsorization, and model frame"),
                ("src/features.py", "Leakage-safe agricultural feature transformations"),
                ("src/modeling.py", "Four-model training, selection, diagnostics, importance, and metadata"),
                ("src/weather_service.py", "Open-Meteo client, offline climate fallback, WMO labels, and risk rules"),
                ("src/advisory.py", "Transparent seasonal crop and soil suitability scoring"),
                ("dashboard_pages/", "Twelve designed dashboard experiences, including the bilingual crop image library"),
                ("assets/images/crops/", "Forty-five optimized crop visuals mapped to English–Hindi crop profiles"),
                ("assets/images/", "Project hero and seasonal crop visuals"),
                ("data/", "Raw, processed, state, crop, soil, and rotation reference files"),
                ("models/", "Saved pipeline, metrics, predictions, comparison, and feature importance"),
                ("notebooks/", "Reproducible academic analysis and training companion"),
                ("scripts/ & tests/", "Bootstrap, classic ML, optional neural training, verification, and automated checks"),
            ],
            columns=["Component", "Responsibility"],
        )
        st.dataframe(tree, use_container_width=True, hide_index=True, height=520)

    with tabs[2]:
        st.markdown("#### Technology mapped to its purpose")
        groups = [
            ("🐍", "Python", "Project orchestration, reusable modules, scripts, validation, and deployment entry point."),
            ("▦", "NumPy & Pandas", "Synthetic generation, transformations, grouped statistics, EDA, filtering, and exports."),
            ("🧠", "Scikit-learn", "Pipelines, preprocessing, Ridge, Gradient Boosting, Random Forest, Extra Trees, and permutation importance."),
            ("◫", "TensorFlow & Keras", "Optional dense neural regression experiment with dropout, batch normalization, and early stopping."),
            ("↗", "Plotly", "Interactive maps, model diagnostics, weather outlooks, comparisons, rankings, and trends."),
            ("🎨", "Streamlit & CSS", "Responsive multipage dashboard, cached resources, forms, uploads, downloads, navigation, and visual system."),
            ("🌦", "Open-Meteo", "Optional current conditions and seven-day forecast without embedding a private API key."),
            ("✓", "pytest & verification", "Automated checks for data quality, features, model inference, nationwide coverage, and recommendations."),
            ("🚀", "Docker · Render · CI", "Portable runtime, cloud service blueprint, health check, and GitHub Actions workflow."),
        ]
        cols = st.columns(3)
        for index, (icon, title, copy) in enumerate(groups):
            with cols[index % 3]:
                card(icon, title, copy, "Implemented")
        st.markdown("#### Model and data flow details")
        st.dataframe(
            pd.DataFrame(
                [
                    ("Categorical", "State, crop, season, soil type", "Most-frequent imputation + one-hot encoding"),
                    ("Numerical", "Climate, nutrients, farm, history, year", "Median imputation + robust scaling"),
                    ("Engineered", "Water, stress, nutrients, history, input intensity", "Custom scikit-learn transformer"),
                    ("Target", "Yield tonnes per hectare", "Held-out regression evaluation"),
                    ("Leakage guard", "Current production", "Excluded because production ÷ area defines yield"),
                ],
                columns=["Layer", "Fields", "Implementation"],
            ),
            hide_index=True,
            use_container_width=True,
        )

    with tabs[3]:
        st.markdown("#### Local setup in five steps")
        steps = st.columns(5)
        for column, number, title, copy in zip(
            steps,
            ["01", "02", "03", "04", "05"],
            ["Extract", "Environment", "Install", "Bootstrap", "Launch"],
            ["Open the downloaded ZIP", "Create and activate .venv", "Install requirements.txt", "Generate/train if needed", "Run app.py with Streamlit"],
        ):
            with column:
                st.markdown(f'<div class="step-card"><span class="step-number">{number}</span><h3>{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)
        st.code(
            """cd crop-yield-prediction-system
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/bootstrap.py
streamlit run app.py""",
            language="bash",
        )
        r1, r2 = st.columns(2)
        with r1:
            st.markdown("#### Retrain and test")
            st.code(
                """python scripts/train_models.py
python scripts/verify_project.py
pytest -q

# Optional TensorFlow/Keras path
pip install -r requirements-advanced.txt
python scripts/train_neural_network.py""",
                language="bash",
            )
        with r2:
            st.markdown("#### Deploy")
            st.markdown(
                """
                <div class="doc-card"><strong>Streamlit Community Cloud</strong><span>Connect the GitHub repository, choose <code>app.py</code>, and deploy using <code>requirements.txt</code>.</span></div>
                <div class="doc-card" style="margin-top:.6rem"><strong>Render</strong><span>Use the included <code>render.yaml</code> blueprint with the dynamic <code>$PORT</code> start command and health check.</span></div>
                <div class="doc-card" style="margin-top:.6rem"><strong>Docker</strong><span>Build the included Dockerfile, expose port 8501, and run the packaged Streamlit service.</span></div>
                """,
                unsafe_allow_html=True,
            )

    with tabs[4]:
        st.markdown(
            """
            <div class="author-panel">
              <span class="label">Project author</span>
              <h2>Aamir Husain Azad</h2>
              <p><b>AI/ML Engineer · Python · Machine Learning · Data Analytics</b></p>
              <p>B.Tech in Computer Science and Engineering with a specialization in Artificial Intelligence and Machine Learning from the University of Engineering and Management, Jaipur (2020–2024).</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        a, b = st.columns([1.1, .9])
        with a:
            st.markdown("#### Professional focus")
            st.write("I build end-to-end machine-learning projects covering data preprocessing, exploratory analysis, feature engineering, model comparison, evaluation, deployment, and user-focused visualization. This major project demonstrates the complete workflow using Indian agricultural decision support as the use case.")
            st.markdown("#### Core skills")
            skills = ["Python", "Machine Learning", "SQL", "NumPy", "Pandas", "Scikit-learn", "TensorFlow/Keras", "Matplotlib", "Seaborn", "Plotly", "Streamlit", "FastAPI", "Power BI", "Excel", "Git/GitHub"]
            st.markdown('<div class="chip-row author-chips">' + "".join(f'<span class="chip">{skill}</span>' for skill in skills) + "</div>", unsafe_allow_html=True)
        with b:
            st.markdown("#### Project evidence")
            evidence = pd.DataFrame(
                [
                    ("Model", metadata["best_model"]),
                    ("Validated records", f"{metadata['data_rows_validated']:,}"),
                    ("Test MAE", f"{metadata['metrics']['MAE']:.4f} t/ha"),
                    ("Test RMSE", f"{metadata['metrics']['RMSE']:.4f} t/ha"),
                    ("Test R²", f"{metadata['metrics']['R2']:.4f}"),
                    ("Test MAPE", f"{metadata['metrics']['MAPE']:.2f}%"),
                ],
                columns=["Evidence", "Current artifact"],
            )
            st.dataframe(evidence, hide_index=True, use_container_width=True)
        l1, l2, l3 = st.columns(3)
        l1.link_button("Open GitHub profile", "https://github.com/Aamiruem", use_container_width=True)
        l2.link_button("Open AI/ML portfolio", "https://aamir-ai-ml-portfolio.aamirhussainazad786.chatgpt.site", use_container_width=True)
        l3.link_button("Open Mental Health ML app", "https://mansik-santulan-scores-1.onrender.com", use_container_width=True)
