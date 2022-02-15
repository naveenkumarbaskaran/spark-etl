"""Data sink connectors."""
from abc import ABC, abstractmethod


class Sink(ABC):
    @abstractmethod
    def write(self, df):
        pass


class DeltaSink(Sink):
    def __init__(self, config):
        self.path = config["path"]
        self.partition_by = config.get("partition_by", [])
        self.mode = config.get("mode", "overwrite")

    def write(self, df):
        writer = df.write.format("delta").mode(self.mode)
        if self.partition_by:
            writer = writer.partitionBy(*self.partition_by)
        writer.save(self.path)


class ParquetSink(Sink):
    def __init__(self, config):
        self.path = config["path"]
        self.mode = config.get("mode", "overwrite")

    def write(self, df):
        df.write.mode(self.mode).parquet(self.path)


def create_sink(config):
    sinks = {"delta": DeltaSink, "parquet": ParquetSink}
    sink_type = config["type"]
    if sink_type not in sinks:
        raise ValueError(f"Unknown sink type: {sink_type}")
    return sinks[sink_type](config)
