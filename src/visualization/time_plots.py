"""
Visualization helpers for time-series plots.
"""
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_time_series(
    df: pd.DataFrame,
    timestamp_col: str,
    value_col: str,
    title: str = "",
    figsize: tuple = (14, 4),
) -> plt.Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(df[timestamp_col], df[value_col], linewidth=0.8)
    ax.set_xlabel("Time")
    ax.set_ylabel(value_col)
    ax.set_title(title or value_col)
    plt.tight_layout()
    return fig


def plot_seasonal_heatmap(
    df: pd.DataFrame,
    value_col: str,
    row: str = "month",
    col: str = "hour",
    figsize: tuple = (14, 6),
) -> plt.Figure:
    """Heatmap of mean pollutant concentration by two time dimensions."""
    pivot = df.groupby([row, col])[value_col].mean().unstack()
    fig, ax = plt.subplots(figsize=figsize)
    sns.heatmap(pivot, ax=ax, cmap="YlOrRd", linewidths=0.3)
    ax.set_title(f"Mean {value_col} by {row} and {col}")
    plt.tight_layout()
    return fig


def plot_model_predictions(
    y_true: pd.Series,
    y_pred,
    title: str = "Actual vs Predicted",
    figsize: tuple = (14, 4),
) -> plt.Figure:
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(y_true.values, label="Actual", linewidth=0.8)
    ax.plot(y_pred, label="Predicted", linewidth=0.8, alpha=0.8)
    ax.set_title(title)
    ax.legend()
    plt.tight_layout()
    return fig
