# Data Dictionary

Complete reference for all columns in the air pollution sensor dataset.

> **Status:** Template — fill in after inspecting raw data in `notebooks/01_data_ingestion/01_01_raw_data_survey.ipynb`

---

## Raw Readings Table

| Column | Data Type | Description | Units | Nullable | Notes |
|--------|-----------|-------------|-------|----------|-------|
| timestamp | datetime64[UTC] | Timestamp of the reading | UTC | No | 3-minute cadence |
| sensor_id | string | Unique identifier for the sensor | — | No | Join key with sensor_metadata |
| pm25 | float32 | Fine particulate matter (≤2.5 µm diameter) | µg/m³ | Yes | WHO annual limit: 5 µg/m³ |
| pm10 | float32 | Coarse particulate matter (≤10 µm diameter) | µg/m³ | Yes | WHO annual limit: 15 µg/m³ |
| no2 | float32 | Nitrogen dioxide | µg/m³ | Yes | WHO annual limit: 10 µg/m³ |
| o3 | float32 | Ozone | µg/m³ | Yes | WHO peak-season limit: 60 µg/m³ |
| co | float32 | Carbon monoxide | mg/m³ | Yes | WHO 24h limit: 4 mg/m³ |
| so2 | float32 | Sulfur dioxide | µg/m³ | Yes | WHO 24h limit: 40 µg/m³ |
| [other columns] | | | | | Fill in after data survey |

---

## Sensor Metadata Table (`data/external/sensor_metadata.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| sensor_id | string | Unique sensor identifier (foreign key) |
| sensor_name | string | Human-readable sensor name |
| latitude | float | Sensor latitude (WGS84) |
| longitude | float | Sensor longitude (WGS84) |
| country_code | string | ISO 3166-1 alpha-2 country code |
| country | string | Country name |
| city | string | Nearest city |
| deployment_date | date | Date sensor became operational |
| is_active | boolean | Whether sensor is currently reporting |

---

## Derived / Engineered Features

These columns are created during the feature engineering phase (`notebooks/05_ml_modeling/05_01_feature_engineering.ipynb`).

| Column | Description | Notebook Created In |
|--------|-------------|---------------------|
| hour | Hour of day (0–23) | 05_01 |
| day_of_week | Day of week (0=Monday) | 05_01 |
| month | Month (1–12) | 05_01 |
| is_weekend | Boolean: Saturday or Sunday | 05_01 |
| pm25_lag_1h | PM2.5 value 1 hour ago (20 readings) | 05_01 |
| pm25_lag_24h | PM2.5 value 24 hours ago | 05_01 |
| pm25_rolling_24h_mean | 24-hour rolling average of PM2.5 | 05_01 |
| season | Meteorological season (0=Winter, 1=Spring, 2=Summer, 3=Autumn) | 05_01 |

---

## Quality Flags

| Flag Value | Meaning |
|-----------|---------|
| 0 | Valid reading |
| 1 | Suspect — outside expected range |
| 2 | Missing / sensor offline |
| 3 | Calibration period |

> Update with actual flag definitions from the dataset documentation.
