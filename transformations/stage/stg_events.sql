

CREATE OR REPLACE VIEW staging.stg_events AS

SELECT
    event_id,
    user_id,
    lower(trim(event_type)) AS event_type,
    event_time::timestamp AS event_time,
    product_id
FROM raw.events
WHERE user_id IS NOT NULL;