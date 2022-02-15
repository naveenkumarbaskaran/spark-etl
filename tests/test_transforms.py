"""Tests for transform functions."""
import pytest
from pyspark.sql import SparkSession
from spark_etl.transforms import apply_transforms


@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder.master("local[1]").appName("test").getOrCreate()


def test_deduplicate(spark):
    data = [(1, "a"), (1, "a"), (2, "b")]
    df = spark.createDataFrame(data, ["id", "val"])
    result = apply_transforms(df, [{"type": "deduplicate", "keys": ["id"]}], spark)
    assert result.count() == 2


def test_filter(spark):
    data = [(1, 100), (2, -5), (3, 50)]
    df = spark.createDataFrame(data, ["id", "amount"])
    result = apply_transforms(df, [{"type": "filter", "condition": "amount > 0"}], spark)
    assert result.count() == 2


def test_sql_transform(spark):
    data = [(1, "alice"), (2, "bob")]
    df = spark.createDataFrame(data, ["id", "name"])
    transforms = [{"type": "sql", "query": "SELECT id, UPPER(name) as name FROM source"}]
    result = apply_transforms(df, transforms, spark)
    names = [r.name for r in result.collect()]
    assert "ALICE" in names
