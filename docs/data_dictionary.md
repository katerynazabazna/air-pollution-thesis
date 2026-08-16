# Data Dictionary

Complete reference for all columns in the air pollution sensor dataset.

**Last updated:** 2026-08-17 — confirmed from actual raw files.

---

## Raw Readings Schema

Each sensor has its own CSV file named `data_SENSORID.csv` (e.g. `data_10001302.csv`).
Total: **9,877 files**, **188 GB**, readings from **2022 onwards**, interval **~15 seconds**.

| Column | Data Type | Description | Units | Nullable |
|--------|-----------|-------------|-------|----------|
| time | datetime | Timestamp of the reading (local or UTC — confirm) | `YYYY/MM/DD HH:MM:SS` | No |
| pm2_5 | float | Fine particulate matter (≤2.5 µm) | µg/m³ | Yes |
| pm10 | float | Coarse particulate matter (≤10 µm) | µg/m³ | Yes |
| temp | float | Ambient temperature | °C | Yes |
| humidity | float | Relative humidity | % (0–100) | Yes |
| pressure | float | Atmospheric pressure | Pa | Yes |

> Sensor ID is encoded in the **filename**, not in the data itself. Extract it with: `sensor_id = filename.stem.replace("data_", "")`

---

## Sensor Metadata (`data/external/sensor_metadata.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| sensor_id | string | Matches the ID in the filename `data_SENSORID.csv` |
| latitude | float | Sensor latitude (WGS84) |
| longitude | float | Sensor longitude (WGS84) |
| country_code | string | ISO 3166-1 alpha-2 |
| country | string | Country name |
| city | string | Nearest city |
| deployment_date | date | Date sensor became operational |
| is_active | boolean | Whether sensor is currently reporting |

> This file needs to be populated from the sensor manufacturer's metadata.

---

## WHO Air Quality Guidelines (`data/external/who_air_quality_limits.csv`)

| Pollutant | Metric | Limit | Unit |
|-----------|--------|-------|------|
| PM2.5 | Annual mean | 5 | µg/m³ |
| PM2.5 | 24h mean | 15 | µg/m³ |
| PM10 | Annual mean | 15 | µg/m³ |
| PM10 | 24h mean | 45 | µg/m³ |

---

## Derived / Engineered Features

Created during feature engineering (`notebooks/05_ml_modeling/05_01_feature_engineering.ipynb`).

| Column | Description |
|--------|-------------|
| sensor_id | Extracted from filename |
| hour | Hour of day (0–23) |
| day_of_week | 0=Monday … 6=Sunday |
| month | Month (1–12) |
| is_weekend | True if Saturday or Sunday |
| season | 0=Winter, 1=Spring, 2=Summer, 3=Autumn |
| pm2_5_lag_1h | PM2.5 value 1 hour ago (240 readings at 15s interval) |
| pm2_5_lag_24h | PM2.5 value 24 hours ago |
| pm2_5_roll_24h_mean | 24-hour rolling average of PM2.5 |
