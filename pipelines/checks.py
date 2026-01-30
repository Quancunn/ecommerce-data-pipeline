from sqlalchemy import create_engine, text
from pipelines.config import pg_url

def run_checks() -> dict:
    eng = create_engine(pg_url(), future=True)
    q = open("sql/03_checks.sql", "r", encoding="utf-8").read()

    results = {}
    with eng.begin() as conn:
        # execute each statement separated by semicolon safely (basic)
        stmts = [s.strip() for s in q.split(";") if s.strip()]
        for i, stmt in enumerate(stmts, start=1):
            rows = conn.execute(text(stmt)).mappings().all()
            results[f"check_{i}"] = rows

    # Basic assertions
    null_email = results["check_1"][0]["null_customer_email"]
    orphan_items = results["check_2"][0]["orphan_order_items"]

    if null_email != 0:
        raise ValueError(f"Data quality failed: null_customer_email={null_email}")
    if orphan_items != 0:
        raise ValueError(f"Data quality failed: orphan_order_items={orphan_items}")

    return results

if __name__ == "__main__":
    out = run_checks()
    print("Checks OK:", out["check_3"][0])
