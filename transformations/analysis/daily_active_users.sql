CREATE OR REPLACE VIEW analytics.daily_active_users AS

SELECT
    DATE_TRUNC('day', event_time) AS activity_day,
    COUNT(DISTINCT user_id) AS daily_active_users
FROM staging.stg_events
GROUP BY activity_day
ORDER BY activity_day;