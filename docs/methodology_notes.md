# Methodology Notes

Running log of analytical decisions, choices, and their rationale.
Update this file whenever you make a significant methodological decision.

---

## Data Processing

### Parquet Conversion
- **Decision:** Convert all raw CSV files to Parquet partitioned by year and month
- **Rationale:** Reduces storage ~60-80%, enables column-pruning queries, 10-50x faster than scanning CSVs
- **Tool used:** Dask + PyArrow
- **Notebook:** `01_03_parquet_conversion.ipynb`

---

## Time-Series Analysis

### Forecasting Model Selection
- **Decision:** Prophet for supplementary forecasting, XGBoost as primary model
- **Rationale:** Prophet handles multiple seasonalities (daily, weekly, yearly) and is robust to missing data; XGBoost outperformed Prophet on RMSE and R² in evaluation
- **Notebook:** `04_02_prophet_forecasting.ipynb`, `04_01_ml_forecasting.ipynb`

---

## Machine Learning

### Train/Test Split
- **Decision:** Time-series split (NOT random split)
- **Rationale:** Random split leaks future information into training — a methodological error that inflates performance metrics. Time-series split preserves temporal order.
- **Notebook:** `04_01_ml_forecasting.ipynb`

### Final Model Selection
- **Decision:** XGBoost
- **Rationale:** Best performance across all metrics vs LightGBM and Prophet
- **Metrics:** RMSE = 4.68 µg/m³ · R² = 0.783 · MAPE = 26.4%
- **Notebook:** `04_01_ml_forecasting.ipynb`

---

## Known Limitations

- Sensor registry contains coordinates for only 3,534 of 9,877 sensors; remaining ~6,343 sensors excluded from geospatial analysis
- 90% of sensors are in Europe — global conclusions are limited
- Small number of sensors (< 10) in non-European countries (China, India, Armenia) makes country-level statistics unreliable outside Europe
