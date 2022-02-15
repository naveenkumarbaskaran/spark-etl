# spark-etl

Production-grade ETL pipeline framework built on PySpark.
Extract from multiple sources, transform with SQL or Python, load to data lake.

## Features
- YAML-driven pipeline definitions
- Source connectors: PostgreSQL, S3/Parquet, CSV, JDBC
- Built-in data quality checks (null %, uniqueness, schema drift)
- Delta Lake output with partitioning
- Slack alerting on failures
- Comprehensive logging and metrics

## Quick Start
```bash
pip install -r requirements.txt
python -m spark_etl run --pipeline pipelines/daily_orders.yaml
```

## Pipeline Definition
```yaml
pipeline:
  name: daily_orders
  schedule: "0 2 * * *"
  source:
    type: postgres
    table: orders
    incremental_key: updated_at
  transforms:
    - type: sql
      query: "SELECT *, YEAR(order_date) as order_year FROM source"
    - type: deduplicate
      keys: [order_id]
  sink:
    type: delta
    path: s3://lake/orders
    partition_by: [order_year]
  quality:
    - check: null_percent
      column: order_id
      threshold: 0
    - check: row_count_min
      value: 1000
```
