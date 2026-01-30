create schema if not exists raw;
create schema if not exists marts;

create table if not exists raw.customers (
  customer_id        bigint primary key,
  full_name          text not null,
  email              text not null,
  city               text,
  created_at         timestamptz not null,
  ingested_at        timestamptz not null default now()
);

create table if not exists raw.products (
  product_id         bigint primary key,
  product_name       text not null,
  category           text not null,
  unit_price         numeric(12,2) not null,
  active             boolean not null default true,
  ingested_at        timestamptz not null default now()
);

create table if not exists raw.orders (
  order_id           bigint primary key,
  customer_id        bigint not null references raw.customers(customer_id),
  order_ts           timestamptz not null,
  status             text not null,
  payment_method     text not null,
  ingested_at        timestamptz not null default now()
);

create table if not exists raw.order_items (
  order_item_id      bigint primary key,
  order_id           bigint not null references raw.orders(order_id),
  product_id         bigint not null references raw.products(product_id),
  quantity           int not null,
  unit_price         numeric(12,2) not null,
  ingested_at        timestamptz not null default now()
);

-- Helpful indexes
create index if not exists idx_orders_order_ts on raw.orders(order_ts);
create index if not exists idx_order_items_order_id on raw.order_items(order_id);
create index if not exists idx_order_items_product_id on raw.order_items(product_id);
