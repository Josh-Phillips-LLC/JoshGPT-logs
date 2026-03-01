# JoshGPT-logs

Centralized logging scaffold for JoshGPT services using Loki, Grafana, and Vector.

## Architecture

Flow:

1. Docker containers emit stdout/stderr logs.
2. Vector tails Docker logs, normalizes and redacts events.
3. Vector forwards JSON events to Loki.
4. Grafana queries Loki for session and turn-level investigation.

This phase intentionally ingests Docker logs only.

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
{source="docker"} | json | chat_session_id="session-20260301-abc123"
```

```logql
{source="docker"} | json | chat_session_id="session-20260301-abc123" | turn_id="turn-0007"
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

- Phase 1: Docker logs (current).
- Phase 2: Add JoshGPT-vscode and JoshGPT-MCP schema-native instrumentation.
- Phase 3: Add optional LM Studio log adapter when host path standards are finalized.
