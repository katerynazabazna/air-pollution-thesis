-- Global average pollutant concentrations by country
-- Usage: run via query_duckdb() from src/data/loader.py

SELECT
    s.country_code,
    s.country,
    COUNT(DISTINCT r.sensor_id)             AS sensor_count,
    ROUND(AVG(r.pm25), 2)                   AS avg_pm25,
    ROUND(AVG(r.pm10), 2)                   AS avg_pm10,
    ROUND(AVG(r.no2),  2)                   AS avg_no2,
    ROUND(AVG(r.o3),   2)                   AS avg_o3,
    ROUND(STDDEV(r.pm25), 2)                AS std_pm25,
    COUNT(*)                                AS reading_count
FROM readings r
JOIN sensor_metadata s ON r.sensor_id = s.sensor_id
WHERE r.pm25 IS NOT NULL
GROUP BY s.country_code, s.country
ORDER BY avg_pm25 DESC;
