# Correlation Contract

This document defines how correlation IDs must move across services.

## Payload Requirements

When available, emit these fields in every log event:

- `chat_session_id`
- `turn_id`
- `request_id`
- `tool_call_id`

`chat_session_id` and `turn_id` are required by schema.

Also emit:

- `correlation_source` to document where correlation came from.

## HTTP Header Propagation

For service-to-service HTTP calls, propagate:

- `x-chat-session-id`
- `x-turn-id`
- `x-request-id`

### Rules

1. If headers exist on inbound request, pass them unchanged to downstream calls.
2. If `x-request-id` is missing, create one at ingress and propagate it.
3. Loggers should copy header values into JSON payload fields.
4. Correlation resolution order is: explicit payload -> payload `correlation` object -> headers -> `unknown`.

## Tool Call Mapping

When model tool calls are present:

- `tool_call_id` must match the model-provided tool call ID exactly.
- If a service generates child calls from one tool call, keep `tool_call_id` constant and assign unique `request_id` per child call.

## LM Studio Native Adapter

LM Studio native logs may not expose full turn IDs. For that stream:

- Use native IDs directly when present (`correlation_source=native`).
- Otherwise mark as heuristic (`correlation_source=heuristic`) and correlate via time/model/endpoint.
