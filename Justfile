set shell := ["bash", "-lc"]

up:
    docker compose --env-file .env.example -f compose/docker-compose.yml up -d

down:
    docker compose -f compose/docker-compose.yml down

restart: down up

logs:
    docker compose -f compose/docker-compose.yml logs -f --tail=200

validate:
    docker compose -f compose/docker-compose.yml config >/dev/null
    docker run --rm -v "$PWD/vector/vector.yaml:/etc/vector/vector.yaml:ro" "${VECTOR_IMAGE:-timberio/vector:0.40.1-debian}" validate --skip-healthchecks /etc/vector/vector.yaml
    PYTHON_BIN=python3; if [ -x .venv/bin/python ]; then PYTHON_BIN=.venv/bin/python; fi; $PYTHON_BIN scripts/validate_yaml.py
    PYTHON_BIN=python3; if [ -x .venv/bin/python ]; then PYTHON_BIN=.venv/bin/python; fi; $PYTHON_BIN scripts/validate_dashboards.py
    PYTHON_BIN=python3; if [ -x .venv/bin/python ]; then PYTHON_BIN=.venv/bin/python; fi; $PYTHON_BIN scripts/validate_samples.py

dashboards-export:
    @echo "Export dashboards from Grafana UI if manual snapshot is required."
