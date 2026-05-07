with orders as(
    select* from {{ ref('fct_orders')}}
)
select
    -- Truncating the date to the first day of the month
    date_trunc('month', purchased_at) as revenue_month,
    count(distinct order_id) as total_orders,
    sum(payment_value) as total_revenue
from orders
where order_status = 'delivered'
group by 1
order by 1 desc