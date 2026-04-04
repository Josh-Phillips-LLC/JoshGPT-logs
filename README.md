# JoshGPT-logs

Centralized logging scaffold for JoshGPT services using Loki, Grafana, and Vector.

## Architecture

Flow:

1. Docker containers emit stdout/stderr logs.
2. JoshGPT VS Code extension writes NDJSON telemetry in workspace `.joshgpt/logs`.
3. Vector tails Docker logs + VS Code NDJSON, normalizes and redacts events.
4. Vector can optionally tail LM Studio native logs (Phase 3 adapter).
5. Vector forwards JSON events to Loki.
6. Grafana queries Loki for session and turn-level investigation.

## Quick Start

1. Copy defaults (optional local override):

```bash
cp .env.example .env
cp compose/docker-compose.override.example.yml compose/docker-compose.override.yml
```

2. Start stack:

```bash
just up
```

3. Open Grafana:

- URL: `http://localhost:3000`
- User: `admin`
- Password: `admin` (or your local override value)

4. Validate config and schema:

```bash
just validate
```

## Query Examples

In Grafana Explore (Loki), filter by correlation fields kept in JSON body:

```logql
{source=~"docker|vscode|lmstudio-native"} | json | chat_session_id="session-20260301-abc123"
```

```logql
{source=~"docker|vscode|lmstudio-native"} | json | chat_session_id="session-20260301-abc123" | turn_id="turn-0007"
```

```logql
sum by (service) (
  count_over_time({source=~"docker|vscode|lmstudio-native"} | json | chat_session_id="session-20260301-abc123" | turn_id="turn-0007" [5m])
)
```

## Local Mounts

`.env.example` includes default local mount paths:

- `JOSHGPT_VSCODE_LOGS_HOST_PATH` -> host directory mounted to `/mnt/vscode-logs`
- `JOSHGPT_VSCODE_LOG_GLOB` -> Vector glob for VS Code NDJSON
- `JOSHGPT_LMSTUDIO_LOGS_HOST_PATH` -> host directory mounted to `/mnt/lmstudio-logs`
- `JOSHGPT_LMSTUDIO_LOG_GLOB` -> Vector glob for LM Studio native logs

LM Studio ingestion is optional. If no files are present, Vector continues ingesting Docker + VS Code streams.

macOS-first LM Studio path hint:

```bash
/Users/<you>/Library/Application Support/LM Studio/logs
```

## Correlation IDs

Schema fields used for end-to-end grouping:

- `chat_session_id`
- `turn_id`
- `request_id`
- `tool_call_id`

See `docs/correlation-contract.md` for propagation rules.

## Label Safety

Allowed Loki labels are low-cardinality only:

- `service`
- `env`
- `level`
- `source`

Do not label by `chat_session_id`, `turn_id`, `request_id`, or `tool_call_id`.

See `docs/loki-label-policy.md`.

## Public Repository Safety

This repository is public. Do not commit:

- secrets, tokens, API keys
- private filesystem paths
- internal hostnames or environment-specific access details

Use `.env` and `compose/docker-compose.override.yml` for local-only values.

## Rollout Path

- Phase 1: Docker logs scaffold.
- Phase 2: Correlated VS Code + MCP instrumentation and ingestion (current).
- Phase 3: Optional LM Studio native adapter (available, disabled unless log files exist).
