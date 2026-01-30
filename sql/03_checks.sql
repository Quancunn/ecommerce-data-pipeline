-- Null checks
select count(*) as null_customer_email
from raw.customers
where email is null or trim(email) = '';

-- FK integrity checks (should be 0)
select count(*) as orphan_order_items
from raw.order_items oi
left join raw.orders o on o.order_id = oi.order_id
where o.order_id is null;

-- Basic volume checks
select
  (select count(*) from raw.customers) as customers,
  (select count(*) from raw.products) as products,
  (select count(*) from raw.orders) as orders,
  (select count(*) from raw.order_items) as order_items;
