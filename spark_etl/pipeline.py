"""Pipeline orchestrator — coordinates extract, transform, load."""
import structlog
from pyspark.sql import SparkSession
from spark_etl.sources import create_source
from spark_etl.transforms import apply_transforms
from spark_etl.sinks import create_sink
from spark_etl.quality import run_quality_checks

logger = structlog.get_logger()


class Pipeline:
    def __init__(self, config: dict):
        self.name = config["name"]
        self.source_config = config["source"]
        self.transforms = config.get("transforms", [])
        self.sink_config = config["sink"]
        self.quality_checks = config.get("quality", [])

    def validate(self):
        assert self.name, "Pipeline must have a name"
        assert self.source_config.get("type"), "Source type required"
        assert self.sink_config.get("type"), "Sink type required"
        logger.info("pipeline.validated", name=self.name)

    def execute(self):
        logger.info("pipeline.start", name=self.name)

        spark = SparkSession.builder.appName(f"spark-etl-{self.name}").getOrCreate()

        # Extract
        source = create_source(self.source_config, spark)
        df = source.read()
        logger.info("pipeline.extracted", rows=df.count())

        # Transform
        df = apply_transforms(df, self.transforms, spark)
        logger.info("pipeline.transformed", rows=df.count())

        # Quality checks
        if self.quality_checks:
            run_quality_checks(df, self.quality_checks)
            logger.info("pipeline.quality_passed")

        # Load
        sink = create_sink(self.sink_config)
        sink.write(df)
        logger.info("pipeline.complete", name=self.name)

        spark.stop()
