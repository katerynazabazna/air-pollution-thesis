-- Monthly average PM2.5 by country — for trend analysis
-- Produces a time-series suitable for plotting Chapter 4 figures

SELECT
    s.country_code,
    s.country,
    DATE_TRUNC('month', r.timestamp)        AS month,
    ROUND(AVG(r.pm25), 3)                   AS avg_pm25,
    ROUND(AVG(r.pm10), 3)                   AS avg_pm10,
    ROUND(AVG(r.no2),  3)                   AS avg_no2,
    COUNT(*)                                AS reading_count
FROM readings r
JOIN sensor_metadata s ON r.sensor_id = s.sensor_id
WHERE r.pm25 IS NOT NULL
GROUP BY s.country_code, s.country, DATE_TRUNC('month', r.timestamp)
ORDER BY s.country_code, month;
