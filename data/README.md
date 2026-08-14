# Data Directory

This directory contains **placeholder folders only**. The actual data is stored on OneDrive and is never committed to git.

---

## Where Is the Raw Data?

| Machine | Path |
|---------|------|
| Windows laptop | `C:/Users/I585828/OneDrive - SAP SE/THESIS/data` |
| Mac laptop | `/Users/katerynazabazna/THESIS/data` |

---

## Setup on Each Machine

1. Copy `.env.example` to `.env` in the repo root
2. Set `THESIS_DATA_ROOT` to your machine's data path (see table above)
3. Run `python -c "from config.paths import ensure_dirs; ensure_dirs()"` to create the data subdirectories

---

## Data Source

- **Dataset:** Air pollution sensor readings from worldwide sensors (manufacturer: [fill in])
- **Download date:** [fill in]
- **Coverage:** Global, approximately [N] sensors, [N] countries
- **Temporal resolution:** Every 3 minutes
- **Date range:** [fill in start] to [fill in end]
- **Raw size:** ~46 GB
- **Format:** [CSV / JSON — fill in]

---

## Folder Structure Inside THESIS_DATA_ROOT

```
data/
├── raw/              ← Original files as received, never modified
├── interim/          ← Partially cleaned/filtered intermediate files
├── processed/
│   └── readings_parquet/   ← Partitioned Parquet files (first step after ingestion)
└── models/           ← Trained model files (.pkl, .joblib)
```

---

## Schema

| Column | Type | Description | Units |
|--------|------|-------------|-------|
| timestamp | datetime | UTC reading time | |
| sensor_id | string | Unique sensor identifier | |
| latitude | float | Sensor latitude | degrees |
| longitude | float | Sensor longitude | degrees |
| pm25 | float | Fine particulate matter | µg/m³ |
| pm10 | float | Coarse particulate matter | µg/m³ |
| no2 | float | Nitrogen dioxide | µg/m³ |
| o3 | float | Ozone | µg/m³ |
| co | float | Carbon monoxide | mg/m³ |
| so2 | float | Sulfur dioxide | µg/m³ |

> Update this table once you inspect the actual data schema in notebook `01_01_raw_data_survey.ipynb`.

---

## `external/` Directory (in git)

Small reference files committed to the repository:

| File | Description |
|------|-------------|
| `sensor_metadata.csv` | Sensor IDs, locations, deployment dates, country |
| `who_air_quality_limits.csv` | WHO 2021 air quality guideline thresholds |
