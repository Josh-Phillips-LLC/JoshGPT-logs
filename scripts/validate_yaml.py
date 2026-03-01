#!/usr/bin/env python3
"""Basic YAML syntax validation for repo config files."""

from __future__ import annotations

from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parent.parent
YAML_FILES = [
    ROOT / "compose" / "docker-compose.yml",
    ROOT / "compose" / "docker-compose.override.example.yml",
    ROOT / "loki" / "loki-config.yml",
    ROOT / "vector" / "vector.yaml",
    ROOT / "grafana" / "provisioning" / "datasources" / "loki.yaml",
    ROOT / "grafana" / "provisioning" / "dashboards" / "dashboards.yaml",
    ROOT / ".github" / "workflows" / "validate.yml",
]


def main() -> int:
    failed = False
    for path in YAML_FILES:
        try:
            with path.open("r", encoding="utf-8") as fh:
                yaml.safe_load(fh)
            print(f"PASS: {path}")
        except Exception as exc:  # noqa: BLE001
            failed = True
            print(f"FAIL: {path}: {exc}")

    if failed:
        raise SystemExit("YAML validation failed.")

    print("All YAML files parsed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
