''' 1. quantity of records by countries'''
SELECT
    c.country_name,
    COUNT(*) AS total_records
FROM kaggle_sugar_records k
JOIN countries c
    ON k.country_id = c.country_id
GROUP BY c.country_name
ORDER BY total_records DESC;

''' 2. average sugar consumtion through countries'''
SELECT
    c.country_name,
    ROUND(AVG(k.per_capita_sugar_consumption)::numeric, 2)
        AS avg_sugar_consumption
FROM kaggle_sugar_records k
JOIN countries c
    ON k.country_id = c.country_id
GROUP BY c.country_name
ORDER BY avg_sugar_consumption DESC;

''' 3. sugar consumtion changes through years'''
SELECT
    year,
    ROUND(AVG(per_capita_sugar_consumption)::numeric, 2)
        AS avg_sugar_consumption
FROM kaggle_sugar_records
GROUP BY year
ORDER BY year;

''' 4. WHO countries with the highest records'''
SELECT
    c.country_name,
    w.year,
    w.sugar_availability_g_day
FROM who_sugar_availability w
JOIN countries c
    ON w.country_id = c.country_id
ORDER BY w.sugar_availability_g_day DESC
LIMIT 10;


''' 5. sourses comparisson 2019'''
SELECT
    c.country_name,
    ROUND(AVG(k.per_capita_sugar_consumption)::numeric, 2)
        AS kaggle_value,
    ROUND(AVG(w.sugar_availability_g_day)::numeric, 2)
        AS who_value
FROM countries c
JOIN kaggle_sugar_records k
    ON c.country_id = k.country_id
JOIN who_sugar_availability w
    ON c.country_id = w.country_id
WHERE k.year = 2019
  AND w.year = 2019
GROUP BY c.country_name
ORDER BY c.country_name;
