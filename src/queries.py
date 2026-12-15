MONTHLY_SALES_QUERY = """
-- ==========================================================
-- 1. Monthly Sales Trend (Time-Series Analysis)
-- Purpose: Track the total monthly revenue across all years
-- ==========================================================
SELECT
    strftime('%Y-%m', order_purchase_timestamp) AS year_month,
    strftime('%Y', order_purchase_timestamp) AS order_purchase_year,
    CASE strftime('%m', order_purchase_timestamp)
        WHEN '01' THEN 'January'
        WHEN '02' THEN 'February'
        WHEN '03' THEN 'March'
        WHEN '04' THEN 'April'
        WHEN '05' THEN 'May'
        WHEN '06' THEN 'June'
        WHEN '07' THEN 'July'
        WHEN '08' THEN 'August'
        WHEN '09' THEN 'September'
        WHEN '10' THEN 'October'
        WHEN '11' THEN 'November'
        WHEN '12' THEN 'December'
    END AS order_purchase_month,
    CAST(strftime('%m', order_purchase_timestamp) AS INTEGER) AS month_num,
    SUM(op.payment_value) AS total_sales
FROM orders AS o
INNER JOIN order_payments AS op
ON o.order_id = op.order_id
GROUP BY 
    strftime('%Y-%m', order_purchase_timestamp),
    strftime('%Y', order_purchase_timestamp),
    strftime('%m', order_purchase_timestamp)
ORDER BY 
    year_month ASC;
"""

TOP_CATEGORIES_QUERY = """
-- ==========================================================
-- 2. Top 10 Product Categories by Revenue & Volume
-- Purpose: Identify high-performing categories and account for uncategorized sales
-- ==========================================================
SELECT
    COALESCE(p.product_category_name , 'Uncategorized') AS product_category_names,
    COUNT(*) AS number_of_product,
    SUM(oi.price) AS total_price
FROM products AS p
INNER JOIN order_items AS oi
ON p.product_id = oi.product_id 
GROUP BY COALESCE(p.product_category_name , 'Uncategorized')
ORDER BY total_price DESC
LIMIT 10;
"""

PAYMENT_TYPES_QUERY = """
-- ==========================================================
-- 3. Payment Methods Analysis
-- Purpose: Analyze transaction volume, total revenue, and installment patterns by payment type
-- ==========================================================
SELECT 
    op.payment_type,
    COUNT(*) AS number_of_transactions,
    SUM(op.payment_value) AS total_sales_value,
    ROUND(AVG(op.payment_installments), 2) AS average_installments
FROM order_payments AS op 
GROUP BY 
    op.payment_type
ORDER BY 
    number_of_transactions DESC;
"""

QUARTERLY_SALES_QUERY = """
-- ==========================================================
-- 4. Quarterly (Seasonality) Sales Analysis
-- Purpose: Compare revenue, order volume, and average order value
--          across calendar quarters (Q1-Q4) to detect seasonal patterns.
-- ==========================================================
SELECT 
    CASE 
        WHEN strftime('%m', o.order_purchase_timestamp) IN ('01', '02', '03') THEN 'Q1' 
        WHEN strftime('%m', o.order_purchase_timestamp) IN ('04', '05', '06') THEN 'Q2' 
        WHEN strftime('%m', o.order_purchase_timestamp) IN ('07', '08', '09') THEN 'Q3' 
        WHEN strftime('%m', o.order_purchase_timestamp) IN ('10', '11', '12') THEN 'Q4' 
    END AS season_name,
    SUM(oi.price) AS total_price_sale,
    COUNT(*) AS number_of_transactions,
    ROUND(AVG(oi.price), 2) AS average_sale 
FROM orders AS o
INNER JOIN order_items AS oi
ON o.order_id = oi.order_id
GROUP BY 
    season_name 
ORDER BY
    total_price_sale DESC;
"""

TOP_CITIES_QUERY = """
-- ==========================================================
-- 5. Top 15 Cities by Payment Value
-- Purpose: Rank cities by total payment value and calculate
--          each city's percentage of all recorded payments.
-- ==========================================================
SELECT 
    SUM(op.payment_value) AS total_payment_value,
    c.customer_city,
    c.customer_state,
    ROUND((100.0 * SUM(op.payment_value)) / (SUM(SUM(op.payment_value)) OVER()), 2) AS sales_percentage
FROM 
    order_payments AS op
    INNER JOIN orders AS o ON op.order_id = o.order_id 
    INNER JOIN customers AS c ON o.customer_id = c.customer_id 
GROUP BY 
    c.customer_city,
    c.customer_state
ORDER BY 
    total_payment_value DESC 
LIMIT 15;
"""

TOP_CUSTOMERS_QUERY = """
-- 6. Top 15 Customers by Delivered Payment Value and Order Frequency
SELECT 
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS number_of_orders,
    SUM(op.payment_value) AS total_payment_value,
    ROUND((SUM(op.payment_value) * 1.0) / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
FROM customers AS c
INNER JOIN orders AS o ON c.customer_id = o.customer_id 
INNER JOIN order_payments AS op ON o.order_id = op.order_id 
WHERE o.order_status = 'delivered'
GROUP BY 
    c.customer_unique_id 
ORDER BY 
    total_payment_value DESC 
LIMIT 15;
"""

BRAZIL_MAP_QUERY = """
-- Brazil map:
SELECT 
    ge.geolocation_city,
    ge.geolocation_state,
    AVG(ge.geolocation_lat) AS lat,
    AVG(ge.geolocation_lng) AS lng
FROM geolocation AS ge
GROUP BY ge.geolocation_city, ge.geolocation_state; 
"""

KPI_QUERY = """
SELECT 
    COUNT(DISTINCT o.order_id) AS number_of_orders,
    SUM(op.payment_value) AS total_payment_value,
    ROUND((SUM(op.payment_value) * 1.0) / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
FROM 
    order_payments AS op 
INNER JOIN orders AS o ON op.order_id = o.order_id 
WHERE o.order_status = 'delivered';
"""
