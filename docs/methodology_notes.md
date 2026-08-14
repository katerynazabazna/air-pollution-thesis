# Methodology Notes

Running log of analytical decisions, choices, and their rationale.
Update this file whenever you make a significant methodological decision.

---

## Data Processing

### [Date TBD] — Parquet Conversion
- **Decision:** Convert all raw CSV/JSON to Parquet partitioned by year and month
- **Rationale:** Reduces storage ~60-80%, enables column-pruning queries, 10-50x faster than scanning CSVs
- **Tool used:** Dask + PyArrow
- **Notebook:** `01_03_parquet_conversion.ipynb`

### [Date TBD] — Missing Value Strategy
- **Decision:** [fill in after EDA]
- **Rationale:**
- **Notebook:** `02_01_missing_values.ipynb`

### [Date TBD] — Outlier Detection Method
- **Decision:** [fill in]
- **Rationale:**
- **Notebook:** `02_02_outlier_detection.ipynb`

---

## Time-Series Analysis

### [Date TBD] — Stationarity
- **Decision:** [fill in]
- **Test used:** ADF + KPSS
- **Notebook:** `04_01_stationarity_tests.ipynb`

### [Date TBD] — Forecasting Model Selection
- **Decision:** Prophet for main forecasting
- **Rationale:** Handles multiple seasonalities (daily, weekly, yearly), robust to missing data, good default for air quality which has strong calendar-driven patterns
- **Notebook:** `04_04_prophet_forecasting.ipynb`

---

## Machine Learning

### [Date TBD] — Train/Test Split
- **Decision:** Time-series split (NOT random split)
- **Rationale:** Random split leaks future information into training — a methodological error that inflates performance metrics. Time-series split preserves temporal order.
- **Notebook:** `05_02_baseline_models.ipynb`

### [Date TBD] — Final Model Selection
- **Decision:** [fill in after evaluation]
- **Rationale:**
- **Metrics:** RMSE, MAE, R², MAPE
- **Notebook:** `05_04_model_evaluation.ipynb`

---

## Known Limitations

- [Fill in as you discover them during analysis]
