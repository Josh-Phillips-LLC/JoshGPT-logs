# JoshGPT Logging Phase Acceptance Checklist

Use this checklist to validate end-to-end logging after changes in `JoshGPT-vscode`, `JoshGPT-MCP`, or `JoshGPT-logs`.

## Phase 2 Acceptance (VS Code + MCP Correlation)

1. Start stacks:
```bash
cd /Users/josh/Projects/Josh-Phillips-LLC/JoshGPT-MCP
docker compose up --build -d

cd /Users/josh/Projects/Josh-Phillips-LLC/JoshGPT-logs
just up
```

2. Run MCP smoke with fixed IDs:
```bash
cd /Users/josh/Projects/Josh-Phillips-LLC/JoshGPT-MCP
.venv/bin/python scripts/smoke_worker_supervisor_loop.py \
  --chat-session-id session-20260301-e2e-smoke \
  --turn-id turn-e2e-0001
```

3. (Optional) write VS Code NDJSON sample for cross-source view:
```bash
cat > /Users/josh/Projects/Josh-Phillips-LLC/JoshGPT-logs/runtime/vscode-logs/e2e-smoke.ndjson <<'EOF'
{"timestamp":"2026-03-01T14:20:06Z","service":"joshgpt-vscode","level":"info","event":"turn.start","message":"Smoke turn started from extension telemetry.","chat_session_id":"session-20260301-e2e-smoke","turn_id":"turn-e2e-0001","request_id":"smoke-req-vscode-01","component":"chat-runner","operation":"turn","status":"start","correlation_source":"payload","source":"vscode","attrs":{"prompt_chars":52}}
{"timestamp":"2026-03-01T14:20:07Z","service":"joshgpt-vscode","level":"info","event":"turn.complete","message":"Smoke turn completed from extension telemetry.","chat_session_id":"session-20260301-e2e-smoke","turn_id":"turn-e2e-0001","request_id":"smoke-req-vscode-02","component":"chat-runner","operation":"turn","status":"ok","duration_ms":1290,"correlation_source":"payload","source":"vscode","attrs":{"rounds":1}}
EOF
```

4. Verify correlated events in Loki:
```bash
curl -sG 'http://127.0.0.1:3100/loki/api/v1/query' \
  --data-urlencode 'query=sum by (source,service) (count_over_time({source=~"docker|vscode|lmstudio-native"} | json | chat_session_id="session-20260301-e2e-smoke" | turn_id="turn-e2e-0001" [45m]))' | jq
```

Expected:
- `source=docker service=dispatcher`
- `source=docker service=supervisor`
- `source=vscode service=joshgpt-vscode` (when NDJSON sample or live extension telemetry is present)

5. Verify error subset:
```bash
curl -sG 'http://127.0.0.1:3100/loki/api/v1/query' \
  --data-urlencode 'query=sum by (service) (count_over_time({source=~"docker|vscode|lmstudio-native"} | json | chat_session_id="session-20260301-e2e-smoke" | turn_id="turn-e2e-0001" | status=~"error|fail_safe" [45m]))' | jq
```

Pass criteria:
- One query by `chat_session_id + turn_id` reconstructs the flow.
- Correlation IDs are present (`chat_session_id`, `turn_id`, `request_id`).
- Logging is metadata-only by default.

## Phase 3 Acceptance (LM Studio Native Adapter)

1. Mount LM Studio logs path in `.env`/override:
- `JOSHGPT_LMSTUDIO_LOGS_HOST_PATH`
- `JOSHGPT_LMSTUDIO_LOG_GLOB`

2. Restart logs stack:
```bash
cd /Users/josh/Projects/Josh-Phillips-LLC/JoshGPT-logs
just restart
```

3. Trigger at least one LM Studio completion.

4. Verify native source ingestion:
```bash
curl -sG 'http://127.0.0.1:3100/loki/api/v1/query' \
  --data-urlencode 'query=sum by (source,service,correlation_source) (count_over_time({source="lmstudio-native"} | json [45m]))' | jq
```

Pass criteria:
- `source=lmstudio-native` events appear.
- Events use `correlation_source=native` when IDs are present, otherwise `heuristic`.
