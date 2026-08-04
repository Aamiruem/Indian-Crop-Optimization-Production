# Data Dictionary

| Column | Type | Unit / values | Role |
|---|---|---|---|
| record_id | string | CY-XXXXXX | record identifier |
| state | category | Indian state | model input / geography |
| district | category | district | analysis only |
| year | integer | 2010–2024 in demo | model input / history |
| season | category | Kharif, Rabi, Zaid, Whole Year | model input / crop |
| crop | category | ten crop classes | model input / crop |
| soil_type | category | Alluvial, Black, Red, Laterite, Sandy, Loamy, Clay | model input / soil |
| area_hectares | number | hectares | model input / farm |
| rainfall_mm | number | millimetres | model input / climate |
| avg_temperature_c | number | degrees Celsius | model input / climate |
| humidity_pct | number | percent | model input / climate |
| soil_ph | number | pH | model input / soil |
| nitrogen_kg_ha | number | kilograms/hectare | model input / soil |
| phosphorus_kg_ha | number | kilograms/hectare | model input / soil |
| potassium_kg_ha | number | kilograms/hectare | model input / soil |
| irrigation_pct | number | percent of area | model input / farm |
| fertilizer_kg_ha | number | kilograms/hectare | model input / farm |
| pesticide_kg_ha | number | kilograms/hectare | model input / farm |
| previous_production_tonnes | number | tonnes | model input / historical lag |
| production_tonnes | number | tonnes | analysis output; excluded from model |
| yield_tonnes_per_hectare | number | tonnes/hectare | regression target |

See `src/features.py` for engineered variables and `src/data_pipeline.py` for validation ranges and transformation logic.
