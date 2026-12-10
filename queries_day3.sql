DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    id INTEGER,
    region TEXT,
    category TEXT,
    month TEXT,
    amount REAL
);

INSERT INTO sales VALUES
(1, 'South', 'Electronics', 'January', 5000),
(2, 'North', 'Clothing', 'January', 3000),
(3, 'South', 'Clothing', 'February', 2000),
(4, 'East', 'Electronics', 'February', 7000),
(5, 'North', 'Electronics', 'March', 6000),
(6, 'South', 'Electronics', 'March', 8000),
(7, 'East', 'Clothing', 'March', 4000),
(8, 'North', 'Clothing', 'February', 5000);

SELECT * FROM sales;

SELECT COUNT(*) AS total_sales
FROM sales;

SELECT SUM(amount) AS total_revenue
FROM sales;

SELECT AVG(amount) AS average_sales
FROM sales;

SELECT MAX(amount) AS highest_sale
FROM sales;

SELECT MIN(amount) AS lowest_sale
FROM sales;

SELECT region, SUM(amount) AS total_sales
FROM sales
GROUP BY region;

SELECT category, SUM(amount) AS total_sales
FROM sales
GROUP BY category;

SELECT month, SUM(amount) AS monthly_sales
FROM sales
GROUP BY month
HAVING SUM(amount) > 10000;

SELECT
    region,
    amount,
    SUM(amount) OVER(
        PARTITION BY region
    ) AS regional_total
FROM sales;
