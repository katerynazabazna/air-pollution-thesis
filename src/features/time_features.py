"""
Feature engineering for time-series and ML modeling.
"""
import numpy as np
import pandas as pd


def add_calendar_features(df: pd.DataFrame, timestamp_col: str = "timestamp") -> pd.DataFrame:
    """Add hour, day_of_week, month, year, season, is_weekend columns."""
    df = df.copy()
    ts = df[timestamp_col]
    df["hour"] = ts.dt.hour
    df["day_of_week"] = ts.dt.dayofweek      # 0=Monday
    df["month"] = ts.dt.month
    df["year"] = ts.dt.year
    df["is_weekend"] = ts.dt.dayofweek >= 5

    # Meteorological seasons (Northern Hemisphere)
    month_to_season = {12: 0, 1: 0, 2: 0,   # Winter
                       3: 1, 4: 1, 5: 1,    # Spring
                       6: 2, 7: 2, 8: 2,    # Summer
                       9: 3, 10: 3, 11: 3}  # Autumn
    df["season"] = df["month"].map(month_to_season)
    return df


def add_cyclical_encoding(df: pd.DataFrame) -> pd.DataFrame:
    """Encode periodic features (hour, month, day_of_week) as sin/cos pairs.

    Cyclical encoding preserves the circular nature of time features so that
    hour 23 is treated as adjacent to hour 0 by ML models.
    """
    df = df.copy()
    cycles = {"hour": 24, "month": 12, "day_of_week": 7}
    for col, period in cycles.items():
        if col in df.columns:
            df[f"{col}_sin"] = np.sin(2 * np.pi * df[col] / period)
            df[f"{col}_cos"] = np.cos(2 * np.pi * df[col] / period)
    return df


def add_lag_features(
    df: pd.DataFrame,
    target_col: str,
    lags_hours: list[int],
    readings_per_hour: int = 20,  # 3-minute data = 20 readings/hour
    group_col: str = "sensor_id",
) -> pd.DataFrame:
    """Add lagged values of target_col as new columns.

    Args:
        lags_hours: List of lag sizes in hours (e.g., [1, 3, 6, 12, 24, 48])
        readings_per_hour: Number of readings per hour (20 for 3-min data)
        group_col: Compute lags within each sensor group
    """
    df = df.copy()
    for lag_h in lags_hours:
        lag_periods = lag_h * readings_per_hour
        col_name = f"{target_col}_lag_{lag_h}h"
        df[col_name] = df.groupby(group_col)[target_col].shift(lag_periods)
    return df


def add_rolling_features(
    df: pd.DataFrame,
    target_col: str,
    windows_hours: list[int],
    readings_per_hour: int = 20,
    group_col: str = "sensor_id",
) -> pd.DataFrame:
    """Add rolling mean and std of target_col.

    Args:
        windows_hours: Rolling window sizes in hours (e.g., [6, 24, 72])
    """
    df = df.copy()
    for w_h in windows_hours:
        w_periods = w_h * readings_per_hour
        grouped = df.groupby(group_col)[target_col]
        df[f"{target_col}_roll_{w_h}h_mean"] = grouped.transform(
            lambda x: x.rolling(w_periods, min_periods=1).mean()
        )
        df[f"{target_col}_roll_{w_h}h_std"] = grouped.transform(
            lambda x: x.rolling(w_periods, min_periods=1).std()
        )
    return df


def add_sensor_baseline_features(
    df: pd.DataFrame,
    target_col: str = "pm25",
    group_col: str = "sensor_id",
    train_mask: "pd.Series | None" = None,
) -> pd.DataFrame:
    """Add per-sensor mean and std computed on the training rows only.

    train_mask is a boolean Series aligned with df.index marking train rows.
    If None, statistics are computed on the full df (use only for inference).
    These give the model a 'baseline level' prior for each sensor so it does
    not rely solely on recent lags when pollution level shifts between sensors.
    """
    df = df.copy()
    if train_mask is not None:
        stats = (
            df.loc[train_mask]
            .groupby(group_col)[target_col]
            .agg(["mean", "std"])
            .rename(columns={"mean": f"sensor_{target_col}_mean",
                             "std":  f"sensor_{target_col}_std"})
        )
    else:
        stats = (
            df.groupby(group_col)[target_col]
            .agg(["mean", "std"])
            .rename(columns={"mean": f"sensor_{target_col}_mean",
                             "std":  f"sensor_{target_col}_std"})
        )
    df = df.merge(stats, on=group_col, how="left")
    return df
