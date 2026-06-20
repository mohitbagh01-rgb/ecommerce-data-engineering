
CREATE OR REPLACE VIEW staging.stg_users as

SELECT
    user_id,
    trim(name) AS name,
    signup_date::timestamp AS signup_date,
    trim(LOWER(email)) AS email,
    UPPER(TRIM(country)) AS country
FROM raw.users
WHERE user_id IS NOT NULL AND email IS NOT NULL;