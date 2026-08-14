"""
Data loading utilities.

All functions return either a Dask DataFrame (for large/full-dataset operations)
or a Pandas DataFrame (for aggregated/filtered results that fit in memory).
"""
from pathlib import Path

import dask.dataframe as dd
import duckdb
import pandas as pd

from config.paths import PARQUET_DIR, RAW_DATA_DIR


def load_raw_dask(glob_pattern: str = "**/*.csv", **kwargs) -> dd.DataFrame:
    """Load raw CSV files lazily using Dask.

    Use this only for the initial Parquet conversion (notebook 01_03).
    For all subsequent analysis, use load_parquet() or query_duckdb().
    """
    return dd.read_csv(RAW_DATA_DIR / glob_pattern, **kwargs)


def load_parquet(
    filters: list | None = None,
    columns: list[str] | None = None,
) -> dd.DataFrame:
    """Load processed Parquet data lazily using Dask.

    Args:
        filters: PyArrow partition filters, e.g. [("year", "=", 2022)]
        columns: Subset of columns to load (None = all)
    """
    return dd.read_parquet(
        PARQUET_DIR,
        filters=filters,
        columns=columns,
        engine="pyarrow",
    )


def query_duckdb(sql: str, parquet_path: Path | None = None) -> pd.DataFrame:
    """Run a SQL query against the Parquet data using DuckDB.

    DuckDB can query Parquet files directly with standard SQL.
    This is the fastest way to compute aggregations on the full dataset.

    Example:
        df = query_duckdb(
            "SELECT country, AVG(pm25) AS avg_pm25 FROM readings GROUP BY country"
        )
    """
    path = parquet_path or PARQUET_DIR
    con = duckdb.connect()
    # Register the Parquet directory as a view named 'readings'
    con.execute(f"CREATE VIEW readings AS SELECT * FROM read_parquet('{path}/**/*.parquet')")
    result = con.execute(sql).df()
    con.close()
    return result


def convert_csv_to_parquet(
    glob_pattern: str = "**/*.csv",
    partition_cols: list[str] | None = None,
    parse_dates: list[str] | None = None,
) -> None:
    """Convert raw CSV files to partitioned Parquet format.

    Run this once in notebook 01_03_parquet_conversion.ipynb.
    After conversion, use load_parquet() or query_duckdb() for all analysis.
    """
    if partition_cols is None:
        partition_cols = ["year", "month"]
    if parse_dates is None:
        parse_dates = ["timestamp"]

    ddf = dd.read_csv(RAW_DATA_DIR / glob_pattern, parse_dates=parse_dates)

    if "year" not in ddf.columns:
        ddf["year"] = ddf["timestamp"].dt.year
    if "month" not in ddf.columns:
        ddf["month"] = ddf["timestamp"].dt.month

    ddf.to_parquet(
        PARQUET_DIR,
        partition_on=partition_cols,
        engine="pyarrow",
        write_index=False,
    )
    print(f"Parquet files written to {PARQUET_DIR}")
