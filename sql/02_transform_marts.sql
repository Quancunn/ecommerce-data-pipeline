-- Daily sales mart
create table if not exists marts.daily_sales as
select
  date_trunc('day', o.order_ts)::date as order_date,
  count(distinct o.order_id) as orders,
  count(distinct o.customer_id) as customers,
  sum(oi.quantity) as items_sold,
  sum(oi.quantity * oi.unit_price)::numeric(14,2) as gross_revenue
from raw.orders o
join raw.order_items oi on oi.order_id = o.order_id
where o.status in ('PAID','SHIPPED','COMPLETED')
group by 1;

-- Product performance mart
create table if not exists marts.product_performance as
select
  p.product_id,
  p.product_name,
  p.category,
  sum(oi.quantity) as qty_sold,
  sum(oi.quantity * oi.unit_price)::numeric(14,2) as revenue
from raw.order_items oi
join raw.products p on p.product_id = oi.product_id
join raw.orders o on o.order_id = oi.order_id
where o.status in ('PAID','SHIPPED','COMPLETED')
group by 1,2,3;

-- Customer LTV mart
create table if not exists marts.customer_ltv as
select
  c.customer_id,
  c.full_name,
  c.city,
  min(o.order_ts)::date as first_order_date,
  max(o.order_ts)::date as last_order_date,
  count(distinct o.order_id) as total_orders,
  sum(oi.quantity * oi.unit_price)::numeric(14,2) as lifetime_value
from raw.customers c
left join raw.orders o on o.customer_id = c.customer_id and o.status in ('PAID','SHIPPED','COMPLETED')
left join raw.order_items oi on oi.order_id = o.order_id
group by 1,2,3;

-- Rebuild strategy (simple + fast for demo): drop & recreate
-- In real jobs: incremental models / MERGE.
