# Air Pollution Big Data Analysis — Master's Thesis

Global air pollution pattern detection, time-series analysis, and ML-based PM2.5 forecasting
using ~46 GB of worldwide sensor data from a citizen-science network of ~9,877 sensors.

---

## Project Overview

| | |
|---|---|
| **Student** | Kateryna Zabazna |
| **Stack** | Python 3.13 · Jupyter · DuckDB · Dask · LightGBM · XGBoost · Prophet |
| **Raw data** | ~46 GB CSV (OneDrive, not in git) → 72 GB Parquet (local, not in git) |
| **Sensors** | 9,877 worldwide · 4.2 billion hourly readings · July 2019 – August 2026 |
| **Best model** | XGBoost · RMSE = 4.68 µg/m³ · R² = 0.783 · MAPE = 26.4% |
| **Thesis doc** | `thesis/` |

---

## Analysis Status

| Phase | Notebook | Status | Key Output |
|---|---|---|---|
| 00 Environment | `00_01_environment_check` | ✅ Done | All dependencies verified |
| 01 Ingestion | `01_01` → `01_03` | ✅ Done | 72 GB Parquet, 89 partitions |
| 02 EDA | `02_01_exploratory_data_analysis` | ✅ Done | 16 figures, WHO exceedance table |
| 03 Time-Series | `03_01_time_series_analysis` | ✅ Done | STL, ACF/PACF, FFT, stationarity |
| 04 ML Models | `04_01_ml_forecasting` | ✅ Done | XGBoost R²=0.783, SHAP analysis |
| 04 Prophet | `04_02_prophet_forecasting` | ✅ Done | Prophet vs XGBoost comparison |
| 05 Geospatial | `05_01_sensor_location_insights` | ✅ Done | 3,397-sensor map, country stats |

---

## Quick Start

### 1. Clone and set up environment

```bash
git clone <repo-url>
cd air-pollution-thesis
conda env create -f environment.yml
conda activate air-pollution-thesis
```

### 2. Configure data paths

```bash
cp .env.example .env
# Edit .env — set THESIS_DATA_ROOT to your local data folder:
#   Windows: THESIS_DATA_ROOT=C:/Users/<you>/OneDrive - SAP SE/THESIS/air-pollution-thesis/data
#   Mac:     THESIS_DATA_ROOT=/Users/<you>/THESIS/air-pollution-thesis/data
```

### 3. Set up nbstripout (strips notebook outputs before git commits)

```bash
nbstripout --install
```

### 4. Launch JupyterLab

```bash
jupyter lab
```

Run notebooks in order starting from `00_setup_and_validation/`.
All analysis phases are already complete — re-run only if you change the source data.

---

## Repository Structure

```
air-pollution-thesis/
│
├── .env.example                   # Path config template — copy to .env and fill in
├── environment.yml                # Conda environment (Python 3.13 + all dependencies)
│
├── config/
│   └── paths.py                   # All path constants (import from here, never hardcode)
│
├── src/                           # Reusable Python modules imported by all notebooks
│   ├── data/
│   │   └── loader.py              # Dask/DuckDB loaders for raw CSV and Parquet
│   ├── features/
│   │   └── time_features.py       # Lag, rolling window, and cyclical calendar features
│   ├── models/
│   │   ├── ml_models.py           # evaluate_model(), cross_validate_ts(), save/load model
│   │   └── time_series.py         # prepare_prophet_df(), ADF/KPSS wrappers
│   └── utils/
│       └── logger.py              # Project-wide logger (get_logger())
│
├── notebooks/                     # Numbered analysis notebooks — run in order
│   ├── 00_setup_and_validation/
│   │   └── 00_01_environment_check.ipynb
│   ├── 01_data_ingestion/
│   │   ├── 01_01_raw_data_survey.ipynb       # Profile 9,877 raw CSV files
│   │   ├── 01_02_data_cleaning.ipynb         # Physical-limit filtering, deduplication
│   │   └── 01_03_parquet_conversion.ipynb    # Convert to year/month partitioned Parquet
│   ├── 02_eda/
│   │   └── 02_01_exploratory_data_analysis.ipynb  # Distributions, seasonality, WHO compliance
│   ├── 03_time_series/
│   │   └── 03_01_time_series_analysis.ipynb  # STL, stationarity, ACF/PACF, FFT, changepoints
│   ├── 04_ml_models/
│   │   ├── 04_01_ml_forecasting.ipynb        # LightGBM + XGBoost, SHAP, per-sensor metrics
│   │   └── 04_02_prophet_forecasting.ipynb   # Prophet + meteo regressors, vs XGBoost
│   └── 05_geospatial/
│       └── 05_01_sensor_location_insights.ipynb  # Map, country stats, altitude, WHO compliance
│
├── data/
│   ├── external/                  # Small reference files — git-tracked
│   │   ├── cleaning_log.csv           # Per-sensor cleaning outcomes (9,877 rows)
│   │   ├── sensor_metadata.csv        # Coordinates, country, deployment dates
│   │   ├── sensor_survey.csv          # Pre-cleaning quality metrics (9,877 rows)
│   │   └── who_air_quality_limits.csv # WHO 2021 PM2.5 / PM10 guidelines
│   ├── raw/                       # 9,877 raw CSV files — on OneDrive, NOT in git
│   ├── interim/                   # Per-sensor cleaned Parquet — local, NOT in git
│   ├── processed/                 # Year/month partitioned Parquet (72 GB) — NOT in git
│   ├── models/                    # Trained model files — local, NOT in git
│   │   ├── lgbm_pm25_1h.joblib        # LightGBM 1h-ahead forecaster
│   │   └── xgb_pm25_1h.joblib         # XGBoost 1h-ahead forecaster (best model)
│   └── Sensors_NoSensitiveData.csv  # 3,534-sensor registry with coordinates + last PM2.5
│
├── outputs/                       # All analysis outputs — git-tracked
│   ├── figures/                   # 41 publication-quality PNG figures (01_* to 05_*)
│   └── tables/                    # 12 CSV result tables (model metrics, country stats, etc.)
│
├── sql/
│   ├── queries/                   # DuckDB SQL queries (global averages, WHO exceedances)
│   ├── schema/                    # View initialisation templates
│   └── views/                     # Reusable sensor-joined reading views
│
├── docs/
│   ├── data_dictionary.md         # Raw schema, derived features, WHO limits reference
│   └── methodology_notes.md       # Analytical decisions log (transforms, splits, metrics)
│
└── thesis/
    ├── Chapter_4_Results.md       # Results chapter (text)
    └── Chapter_4_Results.html     # Results chapter with all figures embedded (open in browser)
```

---

## Data Pipeline

```
OneDrive (46 GB)          data/interim/              data/processed/
9,877 × CSV files   →    per-sensor Parquet    →    year=YYYY/month=MM/
(raw 15-sec readings)    (cleaned, filtered)        Parquet partitions (72 GB)
        ↓                                                    ↓
  01_01 survey                                     DuckDB SQL queries
  01_02 cleaning                                   (used by all notebooks)
  01_03 conversion
```

**Cleaning steps applied in `01_02`:**
- Drop unparseable timestamps (218,291 rows)
- Remove duplicate timestamps (38,012 rows)
- Mask physical violations as NaN: PM2.5/PM10 [0–1,000 µg/m³], temp [−50–60 °C], humidity [0–100%], pressure [50k–115k Pa]

---

## Key Findings

### 🌍 Cleanest countries (median PM2.5, min. 10 sensors)

| # | Country | Avg PM2.5 |
|---|---|---|
| 1 | Switzerland | 1.7 µg/m³ |
| 2 | Austria | 1.8 µg/m³ |
| 3 | Sweden | 2.1 µg/m³ |
| 4 | Slovenia | 2.0 µg/m³ |
| 5 | Germany | 3.0 µg/m³ |
| 6 | Slovakia | 2.9 µg/m³ |
| 7 | Belgium | 4.0 µg/m³ |
| 8 | France | 4.0 µg/m³ |
| 9 | Netherlands | 4.7 µg/m³ |
| 10 | Poland | 4.8 µg/m³ |

### 🏭 Most polluted countries (median PM2.5, min. 10 sensors)

| # | Country | Avg PM2.5 | WHO limit (5 µg/m³) |
|---|---|---|---|
| 1 | Ukraine | 10.2 µg/m³ | 2× over |
| 2 | Latvia | 9.7 µg/m³ | 2× over |
| 3 | Lithuania | 9.1 µg/m³ | 1.8× over |
| 4 | Spain | 7.7 µg/m³ | 1.5× over |
| 5 | Romania | 6.3 µg/m³ | 1.3× over |
| 6 | Russia | 6.3 µg/m³ | 1.3× over |
| 7 | Italy | 5.9 µg/m³ | 1.2× over |
| 8 | Serbia | 5.9 µg/m³ | 1.2× over |
| 9 | Portugal | 6.3 µg/m³ | 1.3× over |
| 10 | United Kingdom | 5.3 µg/m³ | 1.1× over |

> Outside Europe: **China 45 µg/m³**, **Armenia 39 µg/m³**, **India 29 µg/m³** — but sensor counts are too small (< 10) for reliable country-level conclusions.

### 📅 When is air the most polluted?

| Pattern | Finding |
|---|---|
| **Worst season** | ❄️ Winter — PM2.5 is **89% higher** than in summer (5.3 vs 2.8 µg/m³) |
| **Best season** | ☀️ Summer — lowest pollution, best atmospheric mixing |
| **Worst time of day** | 🌅 Early morning (4–5 AM) — heating + traffic start, no solar mixing yet |
| **Best time of day** | ☀️ Early afternoon (1–2 PM) — sun heats the air, pollutants disperse |
| **Worst day of week** | Weekdays are ~5% more polluted than weekends (traffic & industry) |

### 🌐 Global picture

- **45% of sensors** report air quality worse than the WHO annual guideline
- **1 in 10 sensors** is in air more than 5× worse than WHO recommends
- The network spans **62 countries** — but 90% of sensors are in Europe, so global conclusions are limited

---

## Loading the Trained Models

```python
import joblib
import numpy as np
from config.paths import MODELS_DIR

xgb = joblib.load(MODELS_DIR / "xgb_pm25_1h.joblib")

# features: 30-column DataFrame matching 04_01 feature engineering
# (lags 1/3/6/12/24/48/168h, rolling means/stds, meteo, calendar, sensor baseline)
preds_log = xgb.predict(X_test)
preds_ugm3 = np.expm1(preds_log).clip(min=0)  # back-transform from log1p scale
```

---

## Running SQL Queries via DuckDB

```python
import duckdb
from config.paths import PARQUET_DIR

con = duckdb.connect()
con.execute(f"""
    CREATE VIEW readings AS
    SELECT * FROM read_parquet('{PARQUET_DIR}/**/*.parquet', hive_partitioning=true)
""")

# Example: monthly network-wide PM2.5 median
df = con.execute("""
    SELECT year(timestamp) AS yr, month(timestamp) AS mo, median(pm2_5) AS pm25_median
    FROM readings
    GROUP BY yr, mo
    ORDER BY yr, mo
""").df()
```

SQL templates for common queries are in `sql/queries/`.

---

## Environment Workflow

```bash
# After pulling changes on a second machine:
conda env update -f environment.yml --prune

# After installing a new package:
conda env export > environment.yml
git add environment.yml && git commit -m "add <package> to environment"
```

---

## Thesis Outputs

The full results chapter with all embedded figures is at:

```
thesis/Chapter_4_Results.html   ← open in any browser, fully self-contained
thesis/Chapter_4_Results.md     ← plain text version
```
