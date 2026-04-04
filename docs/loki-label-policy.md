# Loki Label Policy

Loki labels must stay low-cardinality.

## Allowed Labels

- `service`
- `env`
- `level`
- `source`

## Forbidden as Labels

Do not place these high-cardinality values in labels:

- `chat_session_id`
- `turn_id`
- `request_id`
- `tool_call_id`
- `component`
- `operation`
- `endpoint`
- `source_path`
- user IDs, email addresses, or message text

Keep those values in JSON fields and filter with LogQL JSON parsing.

## Why

High-cardinality labels cause index growth, expensive queries, and unstable performance.
