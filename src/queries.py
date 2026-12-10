MONTHLY_SALES_QUERY = """
-- ==========================================================
-- 1. Monthly Sales Trend (Time-Series Analysis)
-- Purpose: Track the total monthly revenue across all years
-- ==========================================================
select
    to_char(order_purchase_timestamp, 'YYYY-MM') as year_month,
    to_char(order_purchase_timestamp, 'YYYY') as order_purchase_year,
    to_char(order_purchase_timestamp, 'Month') as order_purchase_month,
    extract(month from order_purchase_timestamp) as month_num,
    sum(op.payment_value) as total_sales
from orders as o
inner join order_payments as op
on o.order_id = op.order_id
group by 
    to_char(order_purchase_timestamp, 'YYYY-MM'),
    to_char(order_purchase_timestamp, 'YYYY'),
    to_char(order_purchase_timestamp, 'Month'),
    extract(month from order_purchase_timestamp)
order by 
    year_month asc;
    
"""
TOP_CATEGORIES_QUERY = """
-- ==========================================================
-- 2. Top 10 Product Categories by Revenue & Volume
-- Purpose: Identify high-performing categories and account for uncategorized sales
-- ==========================================================
select
    coalesce(p.product_category_name , 'Uncategorized') as product_category_names ,
    count(*) as number_of_product,
    sum(oi.price) as total_price
from products as p
inner join order_items as oi
on p.product_id = oi.product_id 
group by coalesce(p.product_category_name , 'Uncategorized')
order by total_price desc
limit 10 ;
"""
PAYMENT_TYPES_QUERY = """
-- ==========================================================
-- 3. Payment Methods Analysis
-- Purpose: Analyze transaction volume, total revenue, and installment patterns by payment type
-- ==========================================================
select 
    op.payment_type,
    count(*) as number_of_transactions,
    sum(op.payment_value) as total_sales_value,
    round(avg(op.payment_installments), 2) as average_installments
from order_payments as op 
group by 
    op.payment_type
order by 
    number_of_transactions desc;
"""
QUARTERLY_SALES_QUERY = """
-- ==========================================================
-- 4. Quarterly (Seasonality) Sales Analysis
-- Purpose: Compare revenue, order volume, and average order value
--          across calendar quarters (Q1-Q4) to detect seasonal patterns.
-- Note: Data belongs to Olist (Brazil, Southern Hemisphere), so
--       quarter labels are used instead of season names.
-- ==========================================================
select 
    case 
        when extract(quarter from o.order_purchase_timestamp) = 1 then 'Q1' 
        when extract(quarter from o.order_purchase_timestamp) = 2 then 'Q2' 
        when extract(quarter from o.order_purchase_timestamp) = 3 then 'Q3' 
        when extract(quarter from o.order_purchase_timestamp) = 4 then 'Q4' 
    end as season_name ,
    sum(oi.price) as total_price_sale ,
    count(*) as number_of_transactions,
    round(avg(oi.price),2 ) as average_sale 
from orders as o
inner join order_items as oi
on o.order_id = oi.order_id
group by 
    case 
        when extract(quarter from o.order_purchase_timestamp) = 1 then 'Q1' 
        when extract(quarter from o.order_purchase_timestamp) = 2 then 'Q2' 
        when extract(quarter from o.order_purchase_timestamp) = 3 then 'Q3' 
        when extract(quarter from o.order_purchase_timestamp) = 4 then 'Q4' 
    end 
order by
    total_price_sale desc;
"""
TOP_CITIES_QUERY = """
-- ==========================================================
-- 5. Top 15 Cities by Payment Value
-- Purpose: Rank cities by total payment value and calculate
--          each city's percentage of all recorded payments.
-- Note: The percentage is calculated before LIMIT, so it is
--       based on all cities, not only the top 15.
-- ==========================================================
select 
    sum(op.payment_value) as total_payment_value ,
    c.customer_city,
    c.customer_state,
    round((100.0 * sum(op.payment_value))/(sum(sum(op.payment_value)) over()) , 2) as sales_percentage
from 
    order_payments  as op
    inner join orders as o
    on op.order_id =o.order_id 
    inner join customers as c
    on o.customer_id = c.customer_id 
group by 
    c.customer_city,
    c.customer_state
order by 
     total_payment_value desc 
limit 15;
"""
TOP_CUSTOMERS_QUERY = """
-- 6. Top 15 Customers by Delivered Payment Value and Order Frequency
select 
    c.customer_unique_id,
    count(distinct(o.order_id )) as number_of_orders,
    sum(op.payment_value) as total_payment_value,
    round(sum(op.payment_value)/count(distinct(o.order_id )) ::numeric , 2) as avg_order_value
from customers as c
inner join orders as o
on c.customer_id = o.customer_id 
inner join order_payments as op
on o.order_id = op.order_id 
where o.order_status  = 'delivered'
group by 
    c.customer_unique_id 
order by 
    total_payment_value desc 
limit 15 ;
"""
BRAZIL_MAP_QUERY = """
--Brazil map:
select 
    ge.geolocation_city,
    ge.geolocation_state,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY geolocation_lat) AS lat,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY geolocation_lng) AS lng
from geolocation as ge
group by ge.geolocation_city ,ge.geolocation_state; 
"""
KPI_QUERY = """
select 
    count(distinct(o.order_id )) as number_of_orders,
    sum(op.payment_value) as total_payment_value,
    round(sum(op.payment_value)/count(distinct(o.order_id )) ::numeric , 2) as avg_order_value
from 
order_payments as op 
inner join orders as o
on op.order_id = o.order_id 
where o.order_status = 'delivered'

"""