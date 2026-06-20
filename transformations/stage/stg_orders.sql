

CREATE OR REPLACE VIEW staging.stg_orders AS
SELECT
    order_id,
    user_id,
    total_amount,
    LOWER(status) AS status,
    order_time::timestamp AS order_time
FROM raw.orders
WHERE user_id IS NOT NULL;

