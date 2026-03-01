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
    python3 scripts/validate_yaml.py
    python3 scripts/validate_samples.py

dashboards-export:
    @echo "Export dashboards from Grafana UI if manual snapshot is required."
