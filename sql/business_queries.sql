-- Assumes a table named superstore_orders with the cleaned columns below.
-- Rename quoted columns to match your database naming convention.

-- 1. KPI summary
SELECT
    ROUND(SUM("Sales")::numeric, 2) AS total_sales,
    ROUND(SUM("Profit")::numeric, 2) AS total_profit,
    COUNT(DISTINCT "Order ID") AS distinct_orders,
    COUNT(DISTINCT "Customer ID") AS unique_customers
FROM superstore_orders;

-- 2. Sales and profit by category
SELECT "Category",
       ROUND(SUM("Sales")::numeric, 2) AS sales,
       ROUND(SUM("Profit")::numeric, 2) AS profit
FROM superstore_orders
GROUP BY "Category"
ORDER BY sales DESC;

-- 3. Regional performance
SELECT "Region",
       ROUND(SUM("Sales")::numeric, 2) AS sales,
       ROUND(SUM("Profit")::numeric, 2) AS profit
FROM superstore_orders
GROUP BY "Region"
ORDER BY sales DESC;

-- 4. Top 10 customers by sales
SELECT "Customer Name", ROUND(SUM("Sales")::numeric, 2) AS sales
FROM superstore_orders
GROUP BY "Customer Name"
ORDER BY sales DESC
LIMIT 10;
