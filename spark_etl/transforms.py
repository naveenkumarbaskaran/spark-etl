"""Transform functions for pipeline steps."""


def apply_transforms(df, transforms, spark):
    for step in transforms:
        t = step["type"]
        if t == "sql":
            df.createOrReplaceTempView("source")
            df = spark.sql(step["query"])
        elif t == "deduplicate":
            df = df.dropDuplicates(step["keys"])
        elif t == "filter":
            df = df.filter(step["condition"])
        elif t == "rename":
            for old, new in step["columns"].items():
                df = df.withColumnRenamed(old, new)
        else:
            raise ValueError(f"Unknown transform type: {t}")
    return df
