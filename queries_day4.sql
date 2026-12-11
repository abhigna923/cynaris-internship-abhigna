SELECT COUNT(*) AS total_records
FROM north_sales;

SELECT
    id,
    product,
    region,
    amount
FROM north_sales
WHERE amount > (
    SELECT AVG(amount)
    FROM north_sales
)
ORDER BY amount DESC;

SELECT
    n.id,
    n.product,
    n.region,
    n.amount
FROM north_sales n
WHERE n.amount = (
    SELECT MAX(s.amount)
    FROM north_sales s
    WHERE s.region = n.region
)
ORDER BY n.region;

WITH average_sales AS (
    SELECT AVG(amount) AS avg_amount
    FROM north_sales
)
SELECT
    n.id,
    n.product,
    n.region,
    n.amount
FROM north_sales n
CROSS JOIN average_sales a
WHERE n.amount > a.avg_amount
ORDER BY n.amount DESC;

WITH regional_sales AS (
    SELECT
        region,
        SUM(amount) AS total_sales,
        COUNT(*) AS total_transactions,
        AVG(amount) AS average_sale
    FROM north_sales
    GROUP BY region
),

ranked_regions AS (
    SELECT
        region,
        total_sales,
        total_transactions,
        average_sale,
        RANK() OVER (
            ORDER BY total_sales DESC
        ) AS sales_rank
    FROM regional_sales
)

SELECT
    region,
    total_sales,
    total_transactions,
    ROUND(average_sale, 2) AS average_sale,
    sales_rank
FROM ranked_regions
ORDER BY sales_rank;