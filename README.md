# Air Pollution Big Data Analysis — Master's Thesis

Global air pollution pattern detection, time-series analysis, and ML-based air quality prediction using ~46 GB of worldwide sensor data (3-minute resolution).

## Project Overview

- **Student:** Kateryna
- **Stack:** Python 3.11 · Jupyter · DuckDB · Dask · Prophet · LightGBM
- **Code & docs:** This GitHub repository
- **Raw data (46 GB):** OneDrive (not in git — see `data/README.md`)
- **Thesis document:** `thesis/drafts/` (Word .docx)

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
# Edit .env and set THESIS_DATA_ROOT to your local data folder:
#   Windows: C:/Users/I585828/OneDrive - SAP SE/THESIS/data
#   Mac:     /Users/katerynazabazna/THESIS/data
```

### 3. Set up nbstripout (strips notebook outputs before commits)

```bash
nbstripout --install
```

### 4. Launch JupyterLab

```bash
jupyter lab
```

Start with `notebooks/00_setup_and_validation/00_01_environment_check.ipynb`.

## Repository Structure

```
air-pollution-thesis/
├── config/            # Path config and project settings
├── data/              # Gitkeep placeholders only — actual data is on OneDrive
│   └── external/      # Small reference files (WHO limits, sensor metadata)
├── notebooks/         # Analysis notebooks, numbered by phase (00–06)
├── src/               # Reusable Python modules imported by notebooks
├── sql/               # DuckDB/SQLite schema, queries, and views
├── models/            # Trained model files (git-ignored) + metadata (git-tracked)
├── outputs/           # Figures and tables for the thesis
├── thesis/drafts/     # Word (.docx) chapter files
├── tests/             # Unit tests for src/ modules
└── docs/              # Data dictionary, methodology notes, meeting notes
```

## Data

Raw data is **not** stored in this repository. See `data/README.md` for setup instructions.

- ~46 GB of air pollution sensor readings from worldwide sensors
- 3-minute temporal resolution
- Stored on OneDrive, referenced via `THESIS_DATA_ROOT` in `.env`

## Key AI Context Document

See `PROJECT_CONTEXT.md` for the full project handoff document — paste it into any new AI chat session to restore full context.

## Environment Update Workflow

```bash
# After pulling changes on second laptop:
conda env update -f environment.yml --prune

# After installing a new package:
conda env export > environment.yml
git add environment.yml && git commit -m "add <package> to environment"
```
