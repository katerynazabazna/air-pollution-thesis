"""
ML model training and evaluation pipelines.
"""
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit


def time_series_train_test_split(
    df: pd.DataFrame,
    target_col: str,
    feature_cols: list[str],
    test_size: float = 0.2,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """Split into train/test preserving temporal order (no random shuffling)."""
    split_idx = int(len(df) * (1 - test_size))
    train = df.iloc[:split_idx]
    test = df.iloc[split_idx:]
    return (
        train[feature_cols],
        test[feature_cols],
        train[target_col],
        test[target_col],
    )


def evaluate_model(y_true: pd.Series, y_pred: np.ndarray) -> dict:
    """Return a dict of regression metrics.

    MAPE excludes actuals <= 1.0 µg/m³ to avoid division by near-zero values
    inflating the percentage error (common in clean-air sensors).
    SMAPE uses the symmetric formulation so near-zero actuals don't dominate.
    """
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae  = mean_absolute_error(y_true, y_pred)

    # r2_score is undefined (and can be wildly negative) when the test set has
    # near-zero variance — the denominator SS_tot ≈ 0 causes numerical blow-up.
    y_true_arr_r2 = np.asarray(y_true, dtype=float)
    if y_true_arr_r2.std() < 1e-6:
        r2 = np.nan
    else:
        r2 = r2_score(y_true, y_pred)

    y_true_arr = np.asarray(y_true)
    y_pred_arr = np.asarray(y_pred)

    # MAPE — only on rows where actual > 1.0 µg/m³
    mask = y_true_arr > 1.0
    if mask.sum() > 0:
        mape = np.mean(np.abs(
            (y_true_arr[mask] - y_pred_arr[mask]) / y_true_arr[mask]
        )) * 100
    else:
        mape = np.nan

    # SMAPE — symmetric, stable near zero
    denom = (np.abs(y_true_arr) + np.abs(y_pred_arr)) / 2
    safe  = denom > 0
    smape = np.mean(np.abs(y_true_arr[safe] - y_pred_arr[safe]) / denom[safe]) * 100

    return {
        "RMSE":  round(rmse, 4),
        "MAE":   round(mae,  4),
        "R2":    round(r2,   4) if not np.isnan(r2) else np.nan,
        "MAPE":  round(mape, 2) if not np.isnan(mape) else np.nan,
        "SMAPE": round(smape, 2),
    }


def cross_validate_ts(
    model,
    X: pd.DataFrame,
    y: pd.Series,
    n_splits: int = 5,
) -> pd.DataFrame:
    """Time-series cross-validation with expanding window."""
    tscv = TimeSeriesSplit(n_splits=n_splits)
    results = []
    for fold, (train_idx, val_idx) in enumerate(tscv.split(X)):
        model.fit(X.iloc[train_idx], y.iloc[train_idx])
        preds = model.predict(X.iloc[val_idx])
        metrics = evaluate_model(y.iloc[val_idx], preds)
        metrics["fold"] = fold
        results.append(metrics)
    return pd.DataFrame(results)


def save_model(model, path: Path, model_name: str) -> Path:
    """Serialize a trained model to disk."""
    out_path = path / f"{model_name}.joblib"
    joblib.dump(model, out_path)
    return out_path


def load_model(path: Path):
    """Load a serialized model from disk."""
    return joblib.load(path)
