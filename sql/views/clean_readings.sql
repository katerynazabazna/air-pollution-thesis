-- Reusable view: clean readings joined with sensor location
-- Excludes known bad sensors and applies basic validity filters

CREATE OR REPLACE VIEW clean_readings AS
SELECT
    r.timestamp,
    r.sensor_id,
    s.country_code,
    s.country,
    s.city,
    s.latitude,
    s.longitude,
    r.pm25,
    r.pm10,
    r.no2,
    r.o3,
    r.co,
    r.so2
FROM readings r
JOIN sensor_metadata s ON r.sensor_id = s.sensor_id
WHERE
    s.is_active = true
    AND r.pm25  BETWEEN 0 AND 1000
    AND (r.pm10 IS NULL OR r.pm10  BETWEEN 0 AND 2000)
    AND (r.no2  IS NULL OR r.no2   BETWEEN 0 AND 2000)
    AND (r.o3   IS NULL OR r.o3    BETWEEN 0 AND 600);
