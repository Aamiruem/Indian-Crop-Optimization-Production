# Agricultural Production & Crop Yield Prediction System

> Advanced AI/ML major project by **Aamir Husain Azad**  
> B.Tech CSE (Artificial Intelligence & Machine Learning), University of Engineering and Management, Jaipur  
> Status: **Completed academic project**

An end-to-end machine-learning and Streamlit decision-support system that estimates crop yield from climate, soil, crop, farm, geography, and historical production inputs. The project includes reproducible data generation, data-quality engineering, exploratory analysis, leakage-safe feature engineering, multi-model regression comparison, evaluation diagnostics, interactive prediction, scenario analysis, batch scoring, and crop-rotation assistance.

## Dashboard modules

1. **Executive Overview** — problem, solution, model workflow, live KPIs, and feature groups.
2. **Data Explorer** — filters, records, summary statistics, data dictionary, and CSV export.
3. **EDA & Insights** — crop, season, climate, soil, year, and correlation visualizations.
4. **Transformation Lab** — raw-versus-clean data quality, validation actions, and engineered features.
5. **Model Performance** — MAE, RMSE, R², MAPE, model comparison, generalization gap, residuals, actual-versus-predicted plots, and permutation importance.
6. **Yield Predictor** — single-farm prediction, approximate error band, estimated production, and what-if scenarios.
7. **Batch Prediction** — template download, CSV upload, validation, scoring, and prediction export.
8. **Rotation Planner** — transparent soil- and season-assisted rotation recommendations.
9. **Project Documentation** — case study, architecture, technology, run instructions, and author profile.

## Problem and solution

Agricultural yield planning is difficult when rainfall, temperature, humidity, soil, nutrients, irrigation, crop selection, area, and historical production are considered separately. This project joins those inputs in a reusable ML workflow:

```text
Raw records
   → validate + clean
   → engineer agricultural interactions
   → encode + robustly scale
   → train + compare regression models
   → evaluate on held-out data
   → save the best full pipeline
   → serve predictions and visual evidence in Streamlit
```

## Input feature groups

| Group | Features |
|---|---|
| Climate | rainfall, average temperature, humidity |
| Soil | soil type, pH, nitrogen, phosphorus, potassium |
| Farm | cultivated area, irrigation, fertilizer, pesticide |
| Crop | crop type, growing season |
| History | state, year, previous production |

The target is `yield_tonnes_per_hectare`.

## Data engineering

The bundled academic data generator creates a realistic structured dataset and then adds controlled quality problems so the cleaning pipeline can be demonstrated:

- missing climate, soil, nutrient, irrigation, and history values;
- duplicated records;
- invalid area, soil-pH, and humidity values;
- high rainfall and fertilizer outliers.

The processing pipeline performs:

- schema and range validation;
- duplicate removal using business columns;
- crop-and-season grouped numeric imputation;
- mode-based categorical imputation;
- 1st/99th percentile winsorization of input outliers;
- data completeness and quality reporting;
- leakage control.

### Leakage decision

Current `production_tonnes` is excluded from the model because yield is defined as production divided by area. Using current production would leak the answer into the predictors. `previous_production_tonnes` is retained as a historical lag signal.

## Engineered features

- nutrient index from N, P, and K;
- nitrogen-to-phosphorus ratio;
- rainfall–irrigation water availability;
- temperature–humidity climate stress;
- previous-production yield proxy;
- log-transformed area and previous production;
- fertilizer–pesticide input intensity;
- distance from neutral/near-optimal soil pH;
- technology/year index;
- crop–season interaction.

All engineered features are inside the serialized scikit-learn pipeline, ensuring training and prediction use identical logic.

## Models and evaluation

The core deployable workflow compares:

- Ridge Regression baseline;
- Gradient Boosting Regressor;
- Random Forest Regressor;
- Extra Trees Regressor.

The best model is selected by held-out RMSE. The dashboard also reports:

- **MAE** — average absolute error;
- **RMSE** — error metric with a larger-error penalty;
- **R²** — proportion of target variance explained;
- **MAPE** — percentage error with a small-target guard;
- training R² and generalization gap;
- residual distribution and residual-versus-prediction plot;
- actual-versus-predicted chart;
- crop-level error and bias;
- model-agnostic permutation importance.

The optional advanced dependency file adds TensorFlow/Keras, XGBoost, SHAP, and JupyterLab for extension experiments. The core app intentionally uses lighter dependencies so it can deploy reliably on Streamlit Community Cloud.

## Project structure

```text
crop-yield-prediction-system/
├── app.py
├── assets/
│   ├── leaf-mark.svg
│   └── styles.css
├── dashboard_pages/
│   ├── overview.py
│   ├── data_explorer.py
│   ├── eda.py
│   ├── transformation.py
│   ├── model_performance.py
│   ├── predictor.py
│   ├── rotation_planner.py
│   └── documentation.py
├── data/
│   ├── raw/crop_yield_raw.csv
│   ├── processed/crop_yield_processed.csv
│   └── reference/crop_rotation_guide.csv
├── models/
│   ├── best_model.joblib
│   ├── metadata.json
│   ├── model_comparison.csv
│   ├── evaluation_predictions.csv
│   └── feature_importance.csv
├── notebooks/crop_yield_system.ipynb
├── reports/
│   ├── DATA_DICTIONARY.md
│   └── MODEL_CARD.md
├── scripts/
│   ├── bootstrap.py
│   ├── train_models.py
│   ├── train_neural_network.py
│   └── verify_project.py
├── src/
│   ├── config.py
│   ├── data_generation.py
│   ├── data_pipeline.py
│   ├── features.py
│   ├── modeling.py
│   ├── predict.py
│   ├── rotation.py
│   ├── ui.py
│   └── visuals.py
├── tests/test_pipeline.py
├── Dockerfile
├── render.yaml
├── requirements.txt
└── requirements-advanced.txt
```

## Run locally

### 1. Open the project folder

```bash
cd crop-yield-prediction-system
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

For optional TensorFlow/Keras, XGBoost, SHAP, and notebook tooling:

```bash
pip install -r requirements-advanced.txt
```

Run the optional dense neural-network experiment with early stopping, dropout,
batch normalization, and learning-rate reduction:

```bash
python scripts/train_neural_network.py
```

This writes a Keras model, fitted preprocessing objects, training history, and
held-out neural-network metrics under `models/`. It is intentionally separate
from the core Streamlit deployment.

### 4. Generate data and train models

```bash
python scripts/bootstrap.py
```

Use `--force` to rebuild every generated artifact, or `--fast` for a shorter smoke run:

```bash
python scripts/bootstrap.py --force --fast
```

### 5. Launch the browser dashboard

```bash
streamlit run app.py
```

Streamlit normally opens `http://localhost:8501` automatically.

## Verify the project

```bash
python scripts/verify_project.py
pytest -q
```

## Deploy on Streamlit Community Cloud

1. Push the full folder to a GitHub repository.
2. Sign in to Streamlit Community Cloud and create a new app.
3. Select the repository and branch.
4. Set the main file path to `app.py`.
5. Deploy.

The generated data and model artifacts are included, while `app.py` can also rebuild missing artifacts on first start.

## Deploy on Render

The included `render.yaml` defines the build and start commands. Connect the repository as a Blueprint or create a Python web service using:

```text
Build: pip install -r requirements.txt && python scripts/bootstrap.py
Start: streamlit run app.py --server.address 0.0.0.0 --server.port $PORT
```

## Docker

```bash
docker build -t crop-yield-intelligence .
docker run -p 8501:8501 crop-yield-intelligence
```

Open `http://localhost:8501`.

## Technology stack

Python, NumPy, Pandas, scikit-learn, joblib, Plotly, Matplotlib, Seaborn, Streamlit, pytest, Docker, Render, GitHub Actions, with optional TensorFlow, Keras, XGBoost, SHAP, and JupyterLab.

## Responsible-use note

The included dataset is synthetic and designed for academic demonstration. It is not a substitute for government crop statistics, local weather stations, soil tests, remote-sensing data, field trials, or qualified agronomic advice. Validate the model spatially and temporally with authoritative regional data before any real farm, lending, insurance, procurement, or policy decision.

## Author

**Aamir Husain Azad**  
AI/ML Engineer · Data Analytics · Python  
[GitHub](https://github.com/Aamiruem) · [AI/ML Portfolio](https://aamir-ai-ml-portfolio.aamirhussainazad786.chatgpt.site)
