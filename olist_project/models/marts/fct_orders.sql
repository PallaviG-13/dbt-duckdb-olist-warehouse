with orders as (
    select * from {{ ref('stg_orders') }}
),

order_items as (
    -- We'll use the raw source for items directly here for speed
    select * from {{ source('olist_raw', 'order_items') }}
),

payments as (
    select * from {{ ref('stg_payments') }}
)

select
    o.order_id,
    o.customer_id,
    o.order_status,
    o.purchased_at,
    oi.product_id,
    p.payment_value,
    p.payment_type
from orders o
left join order_items oi on o.order_id = oi.order_id
left join payments p on o.order_id = p.order_id