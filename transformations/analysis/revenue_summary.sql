CREATE OR REPLACE VIEW analytics.revenue_summary AS

SELECT DATE_TRUNC('day', order_time) AS day,
       ROUND(SUM(total_amount)::numeric, 2) AS total_revenue,
       COUNT(order_id) AS total_orders
FROM staging.stg_orders
WHERE status = 'completed'
GROUP BY DATE_TRUNC('day', order_time)
ORDER BY day;