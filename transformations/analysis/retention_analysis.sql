CREATE OR REPLACE VIEW analytics.retention_analysis AS

SELECT
    DATE(event_time) - DATE(signup_date) AS days_after_signup,
    COUNT(DISTINCT e.user_id) AS retained_users
FROM staging.stg_events e
JOIN staging.stg_customers u
    ON e.user_id = u.user_id
WHERE DATE(event_time) >= DATE(signup_date)
GROUP BY days_after_signup
ORDER BY days_after_signup;
