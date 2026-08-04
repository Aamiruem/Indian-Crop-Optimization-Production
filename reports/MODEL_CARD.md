# Model Card — Crop Yield Prediction Pipeline

## Summary

This model estimates crop yield in tonnes per hectare from structured agricultural inputs spanning all 28 Indian states and 8 union territories, 45 crop profiles, 11 soil systems, and five season types. It is part of Aamir Husain Azad's completed academic major project.

## Intended use

- academic demonstration of an end-to-end regression workflow;
- comparative model evaluation;
- scenario exploration in a Streamlit interface;
- national crop/soil exploration and transparent seasonal recommendations;
- optional weather-context viewing and threshold-based field-risk signals;
- portfolio and interview explanation.

It is not validated for real agricultural, lending, insurance, procurement, or policy decisions.

## Model selection

The training script compares Ridge Regression, Gradient Boosting, Random Forest, and Extra Trees. It selects the model with the lowest RMSE on a stratified 20% held-out test set. Exact results from the current training run are stored in `models/metadata.json` and `models/model_comparison.csv`.

## Inputs

State, year, season, crop, soil type, cultivated area, rainfall, temperature, humidity, soil pH, N-P-K, irrigation coverage, fertilizer, pesticide, and previous production.

## Target and leakage control

The target is `yield_tonnes_per_hectare`. Current production is excluded because dividing production by cultivated area directly yields the target. Previous production is treated as a lagged historical feature.

## Evaluation

The project stores MAE, RMSE, R², MAPE, training R², generalization gap, residuals, actual-versus-predicted values, crop-level errors, and permutation importance.

## Limitations

- Bundled data is synthetic.
- State, crop, soil, and climate reference entries are representative academic profiles rather than official statistics.
- Optional Open-Meteo weather is forecast context and is not a field-station measurement.
- Spatial and temporal drift is not fully represented.
- Extreme weather, disease, pests, remote sensing, farm practices, and cultivar detail are incomplete.
- The displayed error band is approximate and not a calibrated prediction interval.
- Feature importance is predictive rather than causal.

## Responsible use

Any real-world version requires authoritative local data, spatial/time-based validation, monitoring, human agronomic review, and documented data governance.
