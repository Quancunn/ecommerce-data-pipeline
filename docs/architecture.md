# Architecture — E-commerce Data Pipeline

This document describes the architecture and data flow of the E-commerce Data Pipeline project.

---

## Overview

The pipeline follows a classic **ELT (Extract–Load–Transform)** pattern:

- Generate synthetic e-commerce data using Python (Faker)
- Load data into PostgreSQL RAW tables (normalized schema)
- Transform RAW data into analytics-ready MARTS using SQL
- Validate data quality with automated checks

---

## Logical Architecture Diagram

```text
+---------------------+
|  Data Generator     |
|  (Python + Faker)   |
+----------+----------+
           |
           v
+---------------------+
|  RAW Layer          |
|  PostgreSQL         |
|  raw.customers      |
|  raw.products       |
|  raw.orders         |
|  raw.order_items    |
+----------+----------+
           |
           v
+---------------------+
|  SQL Transformations|
|  (MARTS build)      |
+----------+----------+
           |
           v
+---------------------+
|  MARTS Layer        |
|  marts.daily_sales  |
|  marts.product_perf |
|  marts.customer_ltv |
+----------+----------+
           |
           v
+---------------------+
|  Data Quality       |
|  Checks & Validation|
+---------------------+
```

---

## Data Layers

### RAW Layer

**Purpose**  
Store ingested data in a normalized, near-source format.

**Characteristics**
- One table per entity
- Minimal transformation
- Supports reprocessing and auditing

**Tables**
- `raw.customers`
- `raw.products`
- `raw.orders`
- `raw.order_items`

---

### MARTS Layer

**Purpose**  
Provide analytics-ready tables optimized for reporting and BI tools.

**Characteristics**
- Aggregated business metrics
- Fast analytical queries
- BI-ready structure

**Tables**
- `marts.daily_sales`
- `marts.product_performance`
- `marts.customer_ltv`

---

## Data Flow Execution

```bash
python -m pipelines.run
```

Execution steps:
1. Create schemas and RAW tables (if not exist)
2. Load synthetic data into RAW tables
3. Build MARTS tables using SQL transformations
4. Execute data quality checks

---

## Data Quality Strategy

Quality checks are executed after MARTS creation to ensure reliability of analytical data.

Implemented checks:
- Null or empty value validation on critical fields
- Referential integrity checks between tables
- Row count sanity checks

The pipeline fails fast if data quality requirements are not met.

---

## Design Considerations

- Idempotent loads using UPSERT logic
- Clear separation between ingestion, transformation, and validation
- Local-first execution for Windows environments
- Easy to extend with orchestration or containerization

---

## Future Improvements

- Incremental MARTS builds instead of full rebuilds
- Slowly Changing Dimensions (SCD Type 2)
- Docker Compose for full local stack
- Scheduled orchestration (Prefect / Airflow)
- BI dashboards (Metabase / Power BI)

