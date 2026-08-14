# PROJECT_CONTEXT.md — Air Pollution Big Data Analysis
# Master's Thesis — AI Session Handoff Document
# LAST UPDATED: 2026-08-14

---

## HOW TO USE THIS FILE

**If you are a new AI assistant reading this:** Paste this entire file into your first message to restore full project context. Then ask the student what they want to work on next.

**If you are the student:** Update sections 6, 7, and 8 at the end of each work session so the next session can continue seamlessly.

---

## 1. Project Overview

| Field | Value |
|-------|-------|
| Student | Kateryna |
| Institution | [Fill in university name] |
| Program | [Fill in master's program name] |
| Supervisor | [Fill in supervisor name] |
| Working thesis title | "Global Air Pollution Patterns, Time-Series Analysis, and Machine Learning-Based Air Quality Prediction Using Large-Scale Sensor Data" |
| Target submission | [Fill in date] |
| Current phase | **Phase 0: Project Setup Complete — Ready to begin data ingestion** |

---

## 2. Research Questions

1. What are the global spatial and temporal patterns in air pollution across the available sensor dataset?
2. How do pollutant concentrations (PM2.5, PM10, NO2, etc.) vary by time of day, season, and year?
3. Can a machine learning model accurately predict air quality X hours ahead using historical 3-minute readings?

---

## 3. Dataset Description

| Property | Value |
|----------|-------|
| Source | Air pollution sensor data from worldwide sensors (single manufacturer) |
| Nature | Publicly accessible data |
| Download date | [Fill in] |
| Size | ~46 GB raw |
| Format | [Fill in — CSV / JSON / etc.] |
| Temporal resolution | Every 3 minutes |
| Date range | [Fill in start] to [Fill in end] |
| Approximate sensors | [Fill in after notebook 01_01] |
| Approximate countries | [Fill in after notebook 01_01] |
| Pollutants | PM2.5, PM10, NO2, O3, CO, SO2 (confirm after data survey) |

### Data Storage Locations

| Machine | Raw Data Path |
|---------|--------------|
| Windows laptop | `C:/Users/I585828/OneDrive - SAP SE/THESIS/data/raw/` |
| Mac laptop | `/Users/katerynazabazna/THESIS/data/raw/` |

The 46GB data is stored on OneDrive and is **never committed to git**. Each machine has a local `.env` file setting `THESIS_DATA_ROOT` to the appropriate path.

---

## 4. Repository & Project Structure

**Git repository location:**
- Windows: `C:/Users/I585828/OneDrive - SAP SE/THESIS/air-pollution-thesis/`
- Mac: `/Users/katerynazabazna/THESIS/air-pollution-thesis/`

```
air-pollution-thesis/
├── PROJECT_CONTEXT.md        ← THIS FILE — update after every session
├── README.md                 ← Setup instructions for new machines
├── .env.example              ← Template for local .env (never commit .env itself)
├── environment.yml           ← Conda environment (Python 3.11)
├── config/
│   ├── paths.py              ← ALL file paths defined here — import this everywhere
│   └── settings.yml          ← WHO limits, random seeds, analysis parameters
├── data/
│   ├── README.md             ← Explains OneDrive setup and data schema
│   ├── raw/                  ← EMPTY in git — actual data on OneDrive
│   ├── interim/              ← Intermediate cleaned files (on OneDrive)
│   ├── processed/
│   │   └── readings_parquet/ ← Partitioned Parquet files (on OneDrive)
│   └── external/             ← Small reference CSVs (IN GIT)
│       ├── sensor_metadata.csv
│       └── who_air_quality_limits.csv
├── notebooks/
│   ├── 00_setup_and_validation/   ← Environment and data access checks
│   ├── 01_data_ingestion/         ← Data survey, benchmarking, CSV→Parquet conversion
│   ├── 02_data_cleaning/          ← Missing values, outliers, quality flags
│   ├── 03_exploratory_data_analysis/  ← Global patterns, temporal cycles, correlations
│   ├── 04_time_series_analysis/   ← Stationarity, decomposition, Prophet forecasting
│   ├── 05_ml_modeling/            ← Feature engineering, LightGBM, evaluation, SHAP
│   ├── 06_results_and_visualization/  ← Final thesis figures and tables
│   └── scratch/                   ← Git-ignored throwaway work
├── src/                           ← Reusable Python modules (imported by notebooks)
│   ├── data/loader.py             ← load_raw_dask(), load_parquet(), query_duckdb(), convert_csv_to_parquet()
│   ├── data/cleaner.py            ← run_cleaning_pipeline(), outlier removal, missing value summary
│   ├── features/time_features.py  ← Lag features, rolling features, calendar encoding
│   ├── models/ml_models.py        ← train/test split, evaluate_model(), cross_validate_ts()
│   ├── models/time_series.py      ← adf_test(), kpss_test(), decompose_series(), prepare_prophet_df()
│   ├── visualization/time_plots.py ← plot_time_series(), plot_seasonal_heatmap()
│   ├── visualization/maps.py      ← plot_sensor_map(), plot_choropleth()
│   └── utils/logger.py            ← get_logger()
├── sql/
│   ├── schema/create_tables.sql   ← DuckDB view setup
│   ├── queries/global_averages.sql
│   ├── queries/monthly_trends.sql
│   ├── queries/who_exceedances.sql
│   └── views/clean_readings.sql
├── models/
│   ├── trained/                   ← Git-ignored — large .joblib files on OneDrive
│   └── metadata/model_registry.csv ← Track all trained models and their metrics
├── outputs/
│   ├── figures/chapter_3/         ← Final PNG/SVG figures for thesis chapters
│   ├── figures/chapter_4/
│   ├── figures/chapter_5/
│   └── tables/                    ← CSV/Excel result tables
├── thesis/drafts/                 ← Word .docx chapter files
├── tests/                         ← Unit tests for src/ modules
└── docs/
    ├── data_dictionary.md         ← Column definitions — update after notebook 01_01
    └── methodology_notes.md       ← Running log of analytical decisions
```

---

## 5. Technical Environment

| Item | Value |
|------|-------|
| Language | Python 3.11 |
| Environment manager | Conda |
| Environment name | `air-pollution-thesis` |
| Notebook interface | JupyterLab |
| Big Data engine | DuckDB (SQL on Parquet) + Dask (full-scan pipeline) |
| Time-series forecasting | Prophet + statsmodels |
| ML framework | LightGBM / XGBoost + scikit-learn |
| Model explainability | SHAP |
| Thesis document format | Microsoft Word (.docx) |

### Setup Commands (new machine)

```bash
git clone <repo-url>
cd air-pollution-thesis
conda env create -f environment.yml
conda activate air-pollution-thesis
nbstripout --install          # strips notebook outputs before git commits
cp .env.example .env
# edit .env: set THESIS_DATA_ROOT to local data path
jupyter lab
```

---

## 6. Completed Work

### 2026-08-14 — Project Setup
- [x] Project folder structure created at `C:/Users/I585828/OneDrive - SAP SE/THESIS/air-pollution-thesis/`
- [x] `.gitignore`, `.gitattributes`, `.env.example` created
- [x] `environment.yml` and `requirements.txt` created (Python 3.11 + full analysis stack)
- [x] `config/paths.py` — cross-platform path config using `.env` (works on Windows + Mac)
- [x] `config/settings.yml` — WHO limits, random seed, analysis parameters
- [x] `data/README.md` — OneDrive setup instructions, data schema template
- [x] `data/external/who_air_quality_limits.csv` — WHO 2021 guidelines
- [x] `data/external/sensor_metadata.csv` — placeholder (fill after data survey)
- [x] `docs/data_dictionary.md` — template (fill after notebook 01_01)
- [x] `docs/methodology_notes.md` — running decisions log started
- [x] `src/data/loader.py` — load_raw_dask(), load_parquet(), query_duckdb(), convert_csv_to_parquet()
- [x] `src/data/cleaner.py` — full cleaning pipeline with outlier removal
- [x] `src/features/time_features.py` — lag, rolling, calendar, cyclical features
- [x] `src/models/ml_models.py` — time-series train/test split, evaluation, cross-validation
- [x] `src/models/time_series.py` — ADF/KPSS tests, decomposition, Prophet prep
- [x] `src/visualization/time_plots.py` — time-series and heatmap plots
- [x] `src/visualization/maps.py` — sensor map and choropleth
- [x] `src/utils/logger.py` — logging setup
- [x] SQL scripts: schema, global_averages, monthly_trends, who_exceedances, clean_readings view
- [x] Starter notebooks: 00_01 (environment check), 01_01 (data survey), 01_03 (Parquet conversion)
- [x] Git repository initialized, first commit made

---

## 7. Current Status and Immediate Next Steps

**Current status:** Setup complete. Data not yet loaded or analyzed.

**Next steps (in order):**
1. Copy raw 46GB data to OneDrive at `C:/Users/I585828/OneDrive - SAP SE/THESIS/data/raw/`
2. Create `.env` file: `THESIS_DATA_ROOT=C:/Users/I585828/OneDrive - SAP SE/THESIS/data`
3. Install conda environment: `conda env create -f environment.yml`
4. Run `notebooks/00_setup_and_validation/00_01_environment_check.ipynb`
5. Run `notebooks/01_data_ingestion/01_01_raw_data_survey.ipynb` to understand the data schema
6. Update `data/README.md` and `docs/data_dictionary.md` with actual column names and schema
7. Run `notebooks/01_data_ingestion/01_03_parquet_conversion.ipynb` to convert CSV → Parquet

**Blockers / Open questions:**
- Need to know the actual column names and file format of the raw sensor data
- Need to know the name of the sensor manufacturer (for thesis citations)

---

## 8. Key Architectural Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Data storage | OneDrive (raw) + Git (code) | GitHub cannot host 46GB; OneDrive already available |
| Cross-machine paths | `.env` + `config/paths.py` | Two machines with different OS and accounts; no symlinks needed |
| Data format | Convert CSV → partitioned Parquet immediately | 60-80% size reduction, 10-50x query speedup |
| Big Data query engine | DuckDB | SQL on Parquet files, no server, handles 46GB easily on a laptop |
| Full pipeline processing | Dask | Out-of-memory processing for CSV→Parquet conversion and full-dataset transforms |
| Time-series forecasting | Prophet | Strong multi-seasonality support, robust to missing data, suitable for 3-min air quality data |
| ML model | LightGBM (primary) + XGBoost (comparison) | State-of-the-art for tabular time-series; faster than deep learning; interpretable with SHAP |
| Train/test split | Time-series split (NOT random) | Random split leaks future data into training — methodological error |
| Thesis format | Microsoft Word (.docx) | University requirement; no LaTeX experience |
| Line endings | `.gitattributes` with `* text=auto` | Prevents Windows/Mac CRLF conflicts |
| Notebook outputs | `nbstripout` | Prevents MB of outputs from polluting git history |

---

## 9. Thesis Chapter Status

| Chapter | Title | Status |
|---------|-------|--------|
| 1 | Introduction | Not started |
| 2 | Literature Review | Not started |
| 3 | Methodology | Not started |
| 4 | Results | Not started |
| 5 | Discussion | Not started |
| 6 | Conclusion | Not started |

**Planned thesis structure:**
- Ch.1: Introduction (background on air pollution crisis, research gap, research questions, scope)
- Ch.2: Literature Review (air quality datasets, Big Data in environmental science, time-series analysis, ML for air quality)
- Ch.3: Methodology (dataset description, processing pipeline, EDA approach, time-series framework, ML pipeline)
- Ch.4: Results (dataset profile, global patterns, temporal analysis, forecasting results, ML prediction results)
- Ch.5: Discussion (interpretation of findings, limitations, comparison with literature)
- Ch.6: Conclusion (summary, answers to RQs, contributions, future work)

---

## 10. Known Issues and Limitations

- Schema details (column names, exact pollutants) not yet confirmed — update after notebook 01_01
- Sensor manufacturer name not yet recorded — needed for proper citation in thesis
- Mac laptop setup not yet verified (Windows only so far)

---

## 11. Instructions for the AI Assistant

- This is an academic research project; all work must be original and properly cited
- The thesis is written in **Microsoft Word (.docx)**, not LaTeX
- All Python code must use `pathlib.Path` — never hardcode OS-specific path separators
- All file paths must be imported from `config/paths.py` — never hardcoded in notebooks or src/
- Use `from src.utils.logger import get_logger` for logging in all modules
- Prioritize **correctness and reproducibility** over cleverness
- Do not suggest approaches that require a Spark cluster or cloud compute — this runs on a single laptop
- When writing notebooks, follow the numbering convention `XX_YY_description.ipynb`
- Time-series cross-validation must use `TimeSeriesSplit`, never `KFold` or random splits
- When the student starts a new analysis phase, update section 6 (Completed Work) and section 7 (Next Steps)
