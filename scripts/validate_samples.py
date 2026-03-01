#!/usr/bin/env python3
"""Validate schema and sample log events."""

from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schemas" / "log-event.schema.json"
SAMPLES_DIR = ROOT / "samples" / "log-events"


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    sample_paths = sorted(SAMPLES_DIR.glob("*.json"))
    if not sample_paths:
        raise SystemExit("No sample JSON files found under samples/log-events")

    failed = False
    for sample_path in sample_paths:
        payload = json.loads(sample_path.read_text(encoding="utf-8"))
        errors = sorted(validator.iter_errors(payload), key=lambda e: e.path)
        if errors:
            failed = True
            print(f"FAIL: {sample_path}")
            for err in errors:
                path = ".".join([str(p) for p in err.absolute_path])
                print(f"  - {path or '<root>'}: {err.message}")
        else:
            print(f"PASS: {sample_path}")

    if failed:
        raise SystemExit("Schema validation failed.")

    print("All sample log events passed schema validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
