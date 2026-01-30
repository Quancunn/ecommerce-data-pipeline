from __future__ import annotations
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from pipelines.config import pg_url
from pipelines.generate_data import generate_batch

def engine() -> Engine:
    return create_engine(pg_url(), future=True)

def init_db(eng: Engine) -> None:
    with eng.begin() as conn:
        ddl = open("sql/01_ddl_raw.sql", "r", encoding="utf-8").read()
        conn.execute(text(ddl))

def upsert_many(eng: Engine, table: str, rows: list[dict], pk: str) -> None:
    if not rows:
        return
    cols = list(rows[0].keys())
    col_list = ", ".join(cols)
    param_list = ", ".join([f":{c}" for c in cols])
    update_list = ", ".join([f"{c}=excluded.{c}" for c in cols if c != pk])

    sql = f"""
    insert into {table} ({col_list})
    values ({param_list})
    on conflict ({pk}) do update set
      {update_list},
      ingested_at = now()
    """
    with eng.begin() as conn:
        conn.execute(text(sql), rows)

def load(seed: int = 42) -> None:
    eng = engine()
    init_db(eng)

    batch = generate_batch(seed=seed)
    upsert_many(eng, "raw.customers", batch.customers, pk="customer_id")
    upsert_many(eng, "raw.products", batch.products, pk="product_id")
    upsert_many(eng, "raw.orders", batch.orders, pk="order_id")
    upsert_many(eng, "raw.order_items", batch.order_items, pk="order_item_id")

if __name__ == "__main__":
    load(seed=42)
    print("Loaded raw tables successfully.")
