# Log Event Schema

All services forwarding logs into this stack must emit JSON compatible with
`schemas/log-event.schema.json`.

## Required Fields

- `timestamp` (string)
- `service` (string)
- `level` (string)
- `event` (string)
- `message` (string)
- `chat_session_id` (string)
- `turn_id` (string)

## Optional Fields

- `request_id` (string)
- `tool_call_id` (string)
- `component` (string)
- `operation` (string)
- `status` (string)
- `duration_ms` (number)
- `error_code` (string)
- `correlation_source` (string)
- `model` (string)
- `endpoint` (string)
- `source_path` (string)
- `attrs` (object)
- `env` (string)
- `source` (string)

## Field Intent

- `chat_session_id`: groups all logs belonging to a single chat session.
- `turn_id`: groups logs for one user prompt/assistant response cycle.
- `request_id`: correlates downstream service calls inside a turn.
- `tool_call_id`: maps to model tool-call IDs when tool invocation occurs.
- `component`: finer-grained emitter inside a service (for example `mcp-client`).
- `operation`: normalized operation name (for example `tools/call`).
- `status`: normalized state (`start`, `ok`, `error`, `fail_safe`, `empty`).
- `correlation_source`: where IDs came from (`payload`, `headers`, `native`, `heuristic`, `unknown`).

## Sample

See `samples/log-events/valid-event.json`.
