-- DuckDB schema for air pollution analysis
-- Run this once to create the virtual view over the Parquet data.
-- Replace '/path/to/parquet' with the actual path from config/paths.py.

-- Main readings view (replace path at runtime from Python)
CREATE OR REPLACE VIEW readings AS
SELECT *
FROM read_parquet('/path/to/data/processed/readings_parquet/**/*.parquet');

-- Sensor metadata table (loaded from external CSV)
CREATE OR REPLACE TABLE sensor_metadata AS
SELECT *
FROM read_csv_auto('/path/to/data/external/sensor_metadata.csv');

-- WHO guidelines table
CREATE OR REPLACE TABLE who_limits AS
SELECT *
FROM read_csv_auto('/path/to/data/external/who_air_quality_limits.csv');
