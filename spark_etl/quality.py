"""Data quality checks."""
import structlog

logger = structlog.get_logger()


def run_quality_checks(df, checks):
    total = df.count()
    for check in checks:
        name = check["check"]
        if name == "null_percent":
            col = check["column"]
            threshold = check["threshold"]
            nulls = df.filter(df[col].isNull()).count()
            pct = (nulls / total * 100) if total > 0 else 0
            if pct > threshold:
                raise ValueError(f"Quality check failed: {col} has {pct:.1f}% nulls (threshold: {threshold}%)")
            logger.info("quality.passed", check=name, column=col, null_pct=pct)

        elif name == "row_count_min":
            minimum = check["value"]
            if total < minimum:
                raise ValueError(f"Quality check failed: {total} rows < minimum {minimum}")
            logger.info("quality.passed", check=name, count=total, minimum=minimum)

        elif name == "uniqueness":
            col = check["column"]
            distinct = df.select(col).distinct().count()
            if distinct != total:
                dupes = total - distinct
                raise ValueError(f"Quality check failed: {col} has {dupes} duplicate rows")
            logger.info("quality.passed", check=name, column=col)

        else:
            logger.warning("quality.unknown_check", check=name)
