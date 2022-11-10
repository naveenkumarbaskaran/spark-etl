# spark-etl

Production-grade ETL pipeline framework built on PySpark.
YAML-driven — define pipelines declaratively, execute reliably.

## Features
- YAML-driven pipeline definitions
- Source connectors: PostgreSQL, S3/Parquet, CSV
- SQL and Python transforms (filter, deduplicate, rename)
- Built-in data quality checks (null %, uniqueness, row count)
- Schema drift detection
- Delta Lake output with partitioning
- Slack alerting on failures
- Comprehensive structured logging

## Quick Start
```bash
pip install -r requirements.txt
python -m spark_etl run --pipeline pipelines/daily_orders.yaml
```

## Validate Without Running
```bash
python -m spark_etl validate --pipeline pipelines/daily_orders.yaml
```

## Testing
```bash
pytest tests/ -v
```

## License
MIT
