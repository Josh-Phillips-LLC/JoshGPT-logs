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
- `attrs` (object)
- `env` (string)
- `source` (string)

## Field Intent

- `chat_session_id`: groups all logs belonging to a single chat session.
- `turn_id`: groups logs for one user prompt/assistant response cycle.
- `request_id`: correlates downstream service calls inside a turn.
- `tool_call_id`: maps to model tool-call IDs when tool invocation occurs.

## Sample

See `samples/log-events/valid-event.json`.
