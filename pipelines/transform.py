from sqlalchemy import create_engine, text
from pipelines.config import pg_url

def rebuild_marts() -> None:
    eng = create_engine(pg_url(), future=True)
    with eng.begin() as conn:
        # simple rebuild
        conn.execute(text("drop table if exists marts.daily_sales;"))
        conn.execute(text("drop table if exists marts.product_performance;"))
        conn.execute(text("drop table if exists marts.customer_ltv;"))
        sql = open("sql/02_transform_marts.sql", "r", encoding="utf-8").read()
        conn.execute(text(sql))

if __name__ == "__main__":
    rebuild_marts()
    print("Marts rebuilt successfully.")
