# E-commerce Data Pipeline (Python + PostgreSQL)

An end-to-end **ELT data pipeline** that generates synthetic e-commerce data, loads it into PostgreSQL (RAW layer), transforms it into analytics-ready MARTS, and validates data quality.

This project is designed as a **Data Engineering portfolio project** demonstrating data modeling, SQL transformations, and data quality practices.

---

## What This Project Does

1. Generate synthetic e-commerce data (customers, products, orders, order_items)
2. Load data into PostgreSQL **RAW** tables (normalized schema)
3. Transform RAW data into **MARTS** for analytics
4. Run automated **data quality checks**

---

## Tech Stack

- Python 3.10+
- PostgreSQL 15+
- SQLAlchemy + psycopg2
- Faker (synthetic data generation)
- pgAdmin (database management)

---

## Repository Structure

```text
.
├─ pipelines/
│  ├─ config.py
│  ├─ generate_data.py
│  ├─ load_raw.py
│  ├─ transform.py
│  ├─ checks.py
│  ├─ run.py            # main runner (Windows/local)
│  └─ flow.py           # optional Prefect flow
├─ sql/
│  ├─ 01_ddl_raw.sql
│  ├─ 02_transform_marts.sql
│  └─ 03_checks.sql
├─ docs/
│  ├─ architecture.md
│  └─ data_dictionary.md
├─ .env.example
├─ requirements.txt
└─ README.md
```

---

## Setup (Windows / Local PostgreSQL)

### Step 1 — Install PostgreSQL
Install PostgreSQL 15+ on Windows and ensure the service is running on port **5432**.

### Step 2 — Create Database and User
Using pgAdmin, open **Query Tool** and run:

```sql
CREATE DATABASE edp;

CREATE USER edp_user WITH PASSWORD 'edp_pass';
GRANT ALL PRIVILEGES ON DATABASE edp TO edp_user;
```

---

### Step 3 — Configure Environment Variables

Copy the example environment file:

```bash
copy .env.example .env
```

Edit `.env`:

```env
PGHOST=localhost
PGPORT=5432
PGDATABASE=edp
PGUSER=edp_user
PGPASSWORD=edp_pass
```

---

### Step 4 — Install Python Dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## Run the Pipeline

### Recommended (single command)

```bash
python -m pipelines.run
```

Expected output:

```text
Pipeline OK: {'customers': 80, 'products': 40, 'orders': 200, 'order_items': 529}
```

---

## Run Steps Individually (Optional)

```bash
python -m pipelines.load_raw
python -m pipelines.transform
python -m pipelines.checks
```

---

## Data Model

### RAW Tables

- raw.customers
- raw.products
- raw.orders
- raw.order_items

### MARTS Tables

- marts.daily_sales — daily sales KPIs
- marts.product_performance — revenue and quantity by product
- marts.customer_ltv — customer lifetime value

---

## Data Quality Checks

The pipeline validates data reliability using:

- Null and empty value checks on critical columns
- Referential integrity checks (no orphan records)
- Basic volume sanity checks

Pipeline execution stops if a critical check fails.

---

## Verify Results

Example SQL queries:

```sql
SELECT * FROM marts.daily_sales ORDER BY order_date DESC LIMIT 10;
SELECT * FROM marts.product_performance ORDER BY revenue DESC LIMIT 10;
SELECT * FROM marts.customer_ltv ORDER BY lifetime_value DESC LIMIT 10;
```

---

## Resume Highlights

- Built an end-to-end ELT pipeline using Python and PostgreSQL with a layered warehouse design (RAW → MARTS)
- Developed analytics marts for daily sales, product performance, and customer LTV
- Implemented automated data quality checks to ensure analytical reliability

---

## Future Improvements

- Incremental transformations
- Slowly Changing Dimensions (SCD Type 2)
- Dockerized deployment
- Orchestration with Prefect or Airflow
- BI dashboards (Metabase / Power BI)

