"""
Central path configuration for the air-pollution-thesis project.

All notebooks and scripts import from here — never hardcode paths.
Set THESIS_DATA_ROOT in your local .env file (see .env.example).
"""
import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from repo root
_REPO_ROOT = Path(__file__).parent.parent
load_dotenv(_REPO_ROOT / ".env", override=True)

# ── Repository paths (same on all machines) ──────────────────────────────────
REPO_ROOT       = _REPO_ROOT
CONFIG_DIR      = REPO_ROOT / "config"
NOTEBOOKS_DIR   = REPO_ROOT / "notebooks"
SRC_DIR         = REPO_ROOT / "src"
SQL_DIR         = REPO_ROOT / "sql"
OUTPUTS_DIR     = REPO_ROOT / "outputs"
FIGURES_DIR     = OUTPUTS_DIR / "figures"
TABLES_DIR      = OUTPUTS_DIR / "tables"
MODELS_META_DIR = REPO_ROOT / "models" / "metadata"
THESIS_DIR      = REPO_ROOT / "thesis"
DOCS_DIR        = REPO_ROOT / "docs"
TESTS_DIR       = REPO_ROOT / "tests"

# ── Data paths (machine-specific, set via .env) ───────────────────────────────
_data_root_env = os.getenv("THESIS_DATA_ROOT")
if _data_root_env is None:
    raise EnvironmentError(
        "THESIS_DATA_ROOT is not set. "
        "Copy .env.example to .env and set the path to your local data folder.\n"
        "  Windows: C:/Users/I585828/OneDrive - SAP SE/THESIS/data\n"
        "  Mac:     /Users/katerynazabazna/THESIS/air-pollution-thesis/data"
    )

DATA_ROOT       = Path(_data_root_env)
RAW_DATA_DIR    = DATA_ROOT / "raw"
INTERIM_DIR     = DATA_ROOT / "interim"
PROCESSED_DIR   = DATA_ROOT / "processed"
PARQUET_DIR     = PROCESSED_DIR / "readings_parquet"
EXTERNAL_DIR    = REPO_ROOT / "data" / "external"   # small ref files, in git
MODELS_DIR      = DATA_ROOT / "models"               # large serialized models


def ensure_dirs() -> None:
    """Create all data directories on the current machine if they don't exist."""
    for d in [RAW_DATA_DIR, INTERIM_DIR, PROCESSED_DIR, PARQUET_DIR, MODELS_DIR]:
        d.mkdir(parents=True, exist_ok=True)
