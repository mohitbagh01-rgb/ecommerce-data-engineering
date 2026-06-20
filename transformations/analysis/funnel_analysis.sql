CREATE OR REPLACE VIEW analytics.funnel_analysis AS

WITH ordered_events AS (
    SELECT
        user_id,
        event_type,
        event_time,
        ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY event_time
        ) AS rn
    FROM staging.stg_events
),

filtered AS (
    SELECT *
    FROM ordered_events
    WHERE event_type IN ('view_product', 'add_to_cart', 'purchase')
),

user_funnel AS (
    SELECT
        user_id,

        MAX(CASE WHEN event_type = 'view_product' THEN 1 ELSE 0 END) AS viewed,
        MAX(CASE WHEN event_type = 'add_to_cart' THEN 1 ELSE 0 END) AS added_to_cart,
        MAX(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchased

    FROM filtered
    GROUP BY user_id
)

SELECT
    'view_product' AS event_type,
    COUNT(*) AS unique_users
FROM user_funnel
WHERE viewed = 1

UNION ALL

SELECT
    'add_to_cart',
    COUNT(*)
FROM user_funnel
WHERE added_to_cart = 1

UNION ALL

SELECT
    'purchase',
    COUNT(*)
FROM user_funnel
WHERE purchased = 1;