"""
Data cleaning and quality control pipelines.

All functions accept and return Pandas DataFrames (work on filtered subsets).
For full-dataset cleaning, wrap these in Dask map_partitions().
"""
import numpy as np
import pandas as pd


POLLUTANT_COLS = ["pm2_5", "pm10"]
ENVIRONMENTAL_COLS = ["temp", "humidity", "pressure"]

# Physical upper bounds — readings above these are sensor errors
PHYSICAL_LIMITS = {
    "pm2_5": 1000.0,  # µg/m³
    "pm10":  2000.0,
    "temp":  70.0,    # °C
    "humidity": 100.0,
    "pressure": 110000.0,  # Pa
}


def remove_physical_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """Set readings above physical plausibility limits to NaN."""
    df = df.copy()
    for col, limit in PHYSICAL_LIMITS.items():
        if col in df.columns:
            mask = df[col] > limit
            df.loc[mask, col] = np.nan
    return df


def remove_negative_values(df: pd.DataFrame) -> pd.DataFrame:
    """Set negative pollutant readings to NaN (concentrations cannot be negative)."""
    df = df.copy()
    for col in POLLUTANT_COLS:
        if col in df.columns:
            df.loc[df[col] < 0, col] = np.nan
    return df


def remove_iqr_outliers(
    df: pd.DataFrame,
    cols: list[str] | None = None,
    iqr_multiplier: float = 3.0,
    group_cols: list[str] | None = None,
) -> pd.DataFrame:
    """Remove statistical outliers using the IQR method.

    Args:
        cols: Pollutant columns to check (default: all POLLUTANT_COLS present)
        iqr_multiplier: Values beyond Q1 - k*IQR or Q3 + k*IQR are set to NaN
        group_cols: If provided, compute IQR bounds per group (e.g., per sensor per month)
    """
    df = df.copy()
    target_cols = cols or [c for c in POLLUTANT_COLS if c in df.columns]

    for col in target_cols:
        if group_cols:
            q1 = df.groupby(group_cols)[col].transform("quantile", 0.25)
            q3 = df.groupby(group_cols)[col].transform("quantile", 0.75)
        else:
            q1 = df[col].quantile(0.25)
            q3 = df[col].quantile(0.75)

        iqr = q3 - q1
        lower = q1 - iqr_multiplier * iqr
        upper = q3 + iqr_multiplier * iqr
        df.loc[(df[col] < lower) | (df[col] > upper), col] = np.nan

    return df


def drop_duplicate_timestamps(df: pd.DataFrame, subset: list[str] | None = None) -> pd.DataFrame:
    """Remove duplicate (sensor_id, timestamp) pairs, keeping the first occurrence."""
    if subset is None:
        subset = [c for c in ["sensor_id", "timestamp"] if c in df.columns]
    return df.drop_duplicates(subset=subset, keep="first")


def missing_value_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Return a summary of missing values per column."""
    total = len(df)
    missing = df.isnull().sum()
    return pd.DataFrame({
        "missing_count": missing,
        "missing_pct": (missing / total * 100).round(2),
    }).sort_values("missing_pct", ascending=False)


def run_cleaning_pipeline(df: pd.DataFrame) -> pd.DataFrame:
    """Apply the full cleaning pipeline in sequence."""
    df = drop_duplicate_timestamps(df)
    df = remove_negative_values(df)
    df = remove_physical_outliers(df)
    df = remove_iqr_outliers(df, group_cols=["sensor_id"])
    return df
