# Data Dictionary

| Column | Type | Unit / values | Role |
|---|---|---|---|
| record_id | string | CY-XXXXXX | record identifier |
| state | category | 28 states + 8 union territories | model input / geography |
| district | category | district | analysis only |
| year | integer | 2010–2024 in demo | model input / history |
| season | category | Kharif, Rabi, Zaid, Whole Year, Perennial | model input / crop |
| crop | category | 45 representative crop profiles | model input / crop |
| soil_type | category | 11 Indian soil systems | model input / soil |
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

## Reference tables

- `india_states_and_uts.csv`: state/UT, capital, coordinates, agro-climate zone, representative districts, English and Hindi crop/soil labels, rainfall, and temperature.
- `india_crop_catalog.csv`: English crop name, Hindi crop name, bilingual label, image path, crop group, season, soil, reference yield, optimum rainfall/temperature, and water need.
- `india_soil_guide.csv`: English soil type, Hindi soil name, bilingual label, texture, strength, and focus-crop guidance for 11 soil systems.
- `crop_rotation_guide.csv`: transparent rotation rules and compatibility scores.
