"""Data source connectors."""
from abc import ABC, abstractmethod


class Source(ABC):
    @abstractmethod
    def read(self):
        pass


class PostgresSource(Source):
    def __init__(self, config, spark):
        self.spark = spark
        self.url = config["connection_url"]
        self.table = config["table"]
        self.incremental_key = config.get("incremental_key")

    def read(self):
        return (
            self.spark.read.format("jdbc")
            .option("url", self.url)
            .option("dbtable", self.table)
            .option("driver", "org.postgresql.Driver")
            .load()
        )


class ParquetSource(Source):
    def __init__(self, config, spark):
        self.spark = spark
        self.path = config["path"]

    def read(self):
        return self.spark.read.parquet(self.path)


class CSVSource(Source):
    def __init__(self, config, spark):
        self.spark = spark
        self.path = config["path"]
        self.header = config.get("header", True)

    def read(self):
        return self.spark.read.csv(self.path, header=self.header, inferSchema=True)


def create_source(config, spark):
    sources = {"postgres": PostgresSource, "parquet": ParquetSource, "csv": CSVSource}
    source_type = config["type"]
    if source_type not in sources:
        raise ValueError(f"Unknown source type: {source_type}")
    return sources[source_type](config, spark)
