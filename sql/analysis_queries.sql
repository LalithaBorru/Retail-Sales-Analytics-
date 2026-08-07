-- Retail Sales Analytics: SQL Analysis Queries
-- Table: sales (order_id, order_date, region, category, product, channel,
--                quantity, unit_price, discount_pct, revenue, customer_id,
--                year, month, quarter)

-- 1. Total revenue and order volume by region
SELECT
    region,
    COUNT(DISTINCT order_id)   AS total_orders,
    ROUND(SUM(revenue), 2)     AS total_revenue,
    ROUND(AVG(revenue), 2)     AS avg_order_value
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;

-- 2. Monthly revenue trend by year (for a trend line in the dashboard)
SELECT
    year,
    month,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM sales
GROUP BY year, month
ORDER BY year, month;

-- 3. Top 5 products by revenue contribution
SELECT
    product,
    category,
    ROUND(SUM(revenue), 2) AS product_revenue,
    RANK() OVER (ORDER BY SUM(revenue) DESC) AS revenue_rank
FROM sales
GROUP BY product, category
ORDER BY product_revenue DESC
LIMIT 5;

-- 4. Channel performance: revenue share and average discount given
SELECT
    channel,
    ROUND(SUM(revenue), 2)                          AS total_revenue,
    ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM sales), 2) AS pct_of_total_revenue,
    ROUND(AVG(discount_pct), 2)                     AS avg_discount_pct
FROM sales
GROUP BY channel
ORDER BY total_revenue DESC;

-- 5. Repeat customers: customers with more than one order, and their total spend
SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS orders_placed,
    ROUND(SUM(revenue), 2)   AS total_spend
FROM sales
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY total_spend DESC
LIMIT 10;

-- 6. Category performance by region (identifies underperforming category-region pairs)
SELECT
    region,
    category,
    ROUND(SUM(revenue), 2) AS revenue,
    COUNT(DISTINCT order_id) AS orders
FROM sales
GROUP BY region, category
ORDER BY region, revenue DESC;

-- 7. Quarter-over-quarter revenue growth
WITH quarterly AS (
    SELECT year, quarter, SUM(revenue) AS revenue
    FROM sales
    GROUP BY year, quarter
)
SELECT
    year,
    quarter,
    revenue,
    ROUND(
        100.0 * (revenue - LAG(revenue) OVER (ORDER BY year, quarter))
        / LAG(revenue) OVER (ORDER BY year, quarter), 2
    ) AS qoq_growth_pct
FROM quarterly
ORDER BY year, quarter;
