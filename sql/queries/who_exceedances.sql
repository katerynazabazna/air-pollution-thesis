-- Days where daily average PM2.5 exceeded WHO 24-hour guideline (15 µg/m³)
-- Used in Chapter 4: Results — WHO exceedance analysis

WITH daily_avg AS (
    SELECT
        r.sensor_id,
        s.country_code,
        s.country,
        CAST(r.timestamp AS DATE)           AS reading_date,
        AVG(r.pm25)                         AS daily_avg_pm25,
        AVG(r.pm10)                         AS daily_avg_pm10,
        AVG(r.no2)                          AS daily_avg_no2
    FROM readings r
    JOIN sensor_metadata s ON r.sensor_id = s.sensor_id
    WHERE r.pm25 IS NOT NULL
    GROUP BY r.sensor_id, s.country_code, s.country, CAST(r.timestamp AS DATE)
)
SELECT
    country_code,
    country,
    COUNT(*)                                                    AS total_sensor_days,
    SUM(CASE WHEN daily_avg_pm25 > 15  THEN 1 ELSE 0 END)     AS days_exceeding_pm25_who,
    SUM(CASE WHEN daily_avg_pm10 > 45  THEN 1 ELSE 0 END)     AS days_exceeding_pm10_who,
    SUM(CASE WHEN daily_avg_no2  > 25  THEN 1 ELSE 0 END)     AS days_exceeding_no2_who,
    ROUND(
        100.0 * SUM(CASE WHEN daily_avg_pm25 > 15 THEN 1 ELSE 0 END) / COUNT(*), 1
    )                                                           AS pct_days_exceeding_pm25
FROM daily_avg
GROUP BY country_code, country
ORDER BY pct_days_exceeding_pm25 DESC;
