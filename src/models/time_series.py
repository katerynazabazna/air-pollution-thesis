"""
Time-series analysis utilities: stationarity tests, decomposition, Prophet forecasting.
"""
import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.tsa.seasonal import seasonal_decompose


def adf_test(series: pd.Series, alpha: float = 0.05) -> dict:
    """Augmented Dickey-Fuller stationarity test.

    H0: unit root present (non-stationary). Reject H0 → series is stationary.
    """
    result = adfuller(series.dropna(), autolag="AIC")
    return {
        "test": "ADF",
        "statistic": round(result[0], 4),
        "p_value": round(result[1], 4),
        "is_stationary": result[1] < alpha,
        "critical_values": result[4],
    }


def kpss_test(series: pd.Series, alpha: float = 0.05) -> dict:
    """KPSS stationarity test.

    H0: series is stationary. Reject H0 → series is non-stationary.
    Use together with ADF — they have opposite null hypotheses.
    """
    stat, p_value, _, crit = kpss(series.dropna(), regression="c", nlags="auto")
    return {
        "test": "KPSS",
        "statistic": round(stat, 4),
        "p_value": round(p_value, 4),
        "is_stationary": p_value > alpha,
        "critical_values": crit,
    }


def decompose_series(
    series: pd.Series,
    period: int,
    model: str = "additive",
) -> object:
    """Decompose a time series into trend, seasonal, and residual components.

    Args:
        period: Number of observations per season (e.g., 480 for daily in 3-min data)
        model: 'additive' or 'multiplicative'
    """
    return seasonal_decompose(series.dropna(), model=model, period=period)


def prepare_prophet_df(
    df: pd.DataFrame,
    timestamp_col: str = "timestamp",
    target_col: str = "pm25",
) -> pd.DataFrame:
    """Convert a DataFrame to the format Prophet expects (ds, y columns)."""
    return df[[timestamp_col, target_col]].rename(
        columns={timestamp_col: "ds", target_col: "y"}
    )
