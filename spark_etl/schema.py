"""Schema drift detection."""
import json
import os
import structlog

logger = structlog.get_logger()


def detect_drift(df, schema_path: str) -> dict:
    """Compare DataFrame schema against a stored baseline."""
    current = {f.name: str(f.dataType) for f in df.schema.fields}

    if not os.path.exists(schema_path):
        with open(schema_path, "w") as f:
            json.dump(current, f, indent=2)
        logger.info("schema.baseline_created", path=schema_path)
        return {"status": "new", "added": [], "removed": [], "changed": []}

    with open(schema_path) as f:
        baseline = json.load(f)

    added = [c for c in current if c not in baseline]
    removed = [c for c in baseline if c not in current]
    changed = [c for c in current if c in baseline and current[c] != baseline[c]]

    drift = {"status": "ok", "added": added, "removed": removed, "changed": changed}
    if added or removed or changed:
        drift["status"] = "drift_detected"
        logger.warning("schema.drift", **drift)
    else:
        logger.info("schema.no_drift")

    return drift
