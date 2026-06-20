
CREATE OR REPLACE VIEW staging.stg_products AS

SELECT
    product_id,
    trim(product_name) AS product_name,
    category,
    price
FROM raw.products
WHERE product_id IS NOT NULL AND price > 0;

commit;