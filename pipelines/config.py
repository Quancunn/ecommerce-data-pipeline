import os
from dotenv import load_dotenv

load_dotenv()

def pg_url() -> str:
    host = os.getenv("PGHOST", "localhost")
    port = os.getenv("PGPORT", "5432")
    db   = os.getenv("PGDATABASE", "edp")
    user = os.getenv("PGUSER", "edp_user")
    pw   = os.getenv("PGPASSWORD", "edp_pass")
    return f"postgresql+psycopg2://{user}:{pw}@{host}:{port}/{db}"
