#!/usr/bin/env python3
"""Basic JSON sanity checks for Grafana dashboards."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DASHBOARD_DIR = ROOT / "grafana" / "dashboards"


def main() -> int:
    paths = sorted(DASHBOARD_DIR.glob("*.json"))
    if not paths:
        raise SystemExit(f"No dashboards found in {DASHBOARD_DIR}")

    failed = False
    for path in paths:
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("dashboard root is not a JSON object")
            if not isinstance(payload.get("uid"), str) or not payload["uid"].strip():
                raise ValueError("dashboard uid missing")
            if not isinstance(payload.get("panels"), list):
                raise ValueError("dashboard panels missing or invalid")
            print(f"PASS: {path}")
        except Exception as exc:  # noqa: BLE001
            failed = True
            print(f"FAIL: {path}: {exc}")

    if failed:
        raise SystemExit("Dashboard JSON validation failed.")

    print("All dashboard JSON files passed validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
