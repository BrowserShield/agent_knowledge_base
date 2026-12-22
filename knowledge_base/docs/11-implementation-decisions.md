# 11 — Implementation decisions after Phase I

> **Not Phase I report findings.** This doc records implementation choices made after the report through OpenSpec changes in `browser-agent-specs`. Each choice cites the report requirement or invariant it serves, plus the OpenSpec change that owns it. The report and docs 01–10 remain the findings source of truth. Values the report leaves TBD stay TBD here unless an OpenSpec change closes them.

## Change `add-ai-investigation-agent`

Capability: `backend/ai-investigation` in `browser-agent-specs`. Full contract: `openspec/changes/add-ai-investigation-agent/` (`proposal.md`, `design.md`, `specs/backend/ai-investigation/spec.md`, `tasks.md`).

### Agent SDK and A2A topology

- Runtime libraries: Google ADK Go v2.11.0 (`google.golang.org/adk/v2`) and A2A Go v2.9.0 (`github.com/a2aproject/a2a-go/v2`), with Go directive 1.26.12. New decision; the Phase I report names only an external LLM service (`iface:llm-service`, Tables 3.2/4.5).
- All ADK Go and A2A code lives in `browser-agent-backend/internal/agents`; services and repositories keep domain logic, and the agent package has no path to a decision or rule writer. This serves FR7.3 and §4.2.8 ("AI explains, never decides").
- **Super agent** (`super_agent`) at `/a2a/super`, public card at `/a2a/super/.well-known/agent-card.json`, bearer token for JSON RPC calls, streaming over SSE. It delegates every evidence question to the investigation agent over A2A and returns the specialist answer directly (`agenttool.New(..., SkipSummarization: true)`), so it does not rewrite or invent facts.
- **Investigation agent** (`investigation_agent`) at `/a2a/investigation`, card at `/a2a/investigation/.well-known/agent-card.json`; both card and RPC require the internal bearer token. Its read-only tools are `get_investigation` and `list_investigations` over an `investigation.Reader` port. Analyst queries can name one session or span stored investigations; missing evidence is answered by the agent, not invented.
- A2A v1.0 JSON RPC methods are `SendMessage` and `SendStreamingMessage`. Streaming responses are SSE `data:` frames, each a JSON RPC response carrying an A2A task or status event. Agent cards use JSON RPC binding and live at the standard well-known path. A2A task state stays in memory; investigation records stay in PostgreSQL.
- The Intelo `retail-agents-backend` A2A route was used as a reference for JSON RPC sync/stream framing. Its `message/send` and `message/stream` method spellings predate A2A v1.0, so this change uses the v1.0 `SendMessage` and `SendStreamingMessage` names from a2a-go v2.9.0.

### Model service and configuration

- Use the Azure AI Foundry chat deployment already provisioned by `browser-agent-infra`, through ADK `model/openaimodel` with `APIChatCompletions` (`POST /chat/completions`). The Foundry unified v1 base is `https://<subdomain>.services.ai.azure.com/openai/v1` and the deployment name is the model.
- Config keys are `BOILERPLATE_LLM__BASE_URL`, `BOILERPLATE_LLM__API_KEY` and `BOILERPLATE_LLM__MODEL` under the existing `BOILERPLATE_` loader. The section is optional so the backend boots without agent wiring; when any field is set, all three are required. `browser-agent-infra` currently passes `LLM_*` and must be updated by a task in the change.
- `model/openaimodel` is marked experimental in ADK Go v2.11.0 and ignores `HTTPOptions.Headers`. It is pinned and covered by a gated contract test (`BROWSER_SHIELD_LLM_CONTRACT=1`) against the Foundry endpoint. Tools are in-process ADK function tools; no MCP server or external tool framework is added.

### Investigation storage and evidence snapshot

- One PostgreSQL table, `investigations`, with `id`, `session_id`, `requester`, `status`, JSONB `evidence_snapshot`, `summary`, `explanation`, `recommendation`, `citations`, `model_id`, `failure_reason`, `created_at`, `started_at` and `completed_at`. No model prompt or raw model response is stored.
- The snapshot is a JSON object with `schema_version`, `captured_at`, `signals`, `risk_indicators`, `rule_hits`, `similarity_result`, `session_anomalies` and `decision`. These are internal record sections, not the TBD-6/TBD-11 public fingerprint wire schema.
- `status` is `pending`, `running`, `completed` or `failed`. A partial unique index enforces at most one open (`pending` or `running`) investigation per session. Completed rows require result fields and `model_id`; failed rows require `failure_reason`; terminal rows are immutable and status only moves forward. `session_id` is a UUID reference without a foreign key until a sessions table exists.
- The report's `InvestigationRecord` (Table 4.7) and `investigations` store (Table 4.9) are the source requirements; the concrete columns, constraints and snapshot sections are new decisions recorded in the OpenSpec change.

### Queue, validation and admin API

- Request through a service method or authenticated admin endpoint with a session ID and evidence snapshot. `requester` comes from the auth context, never the request body. The service returns the existing open investigation for a repeat request, inserts a pending row, and enqueues a low queue asynq task whose task ID is the investigation ID. A pending sweep re-enqueues pending rows left without a job. This serves Table 4.4 (low queue, one open per session) and NFR3.
- Model errors, timeouts and invalid output retry with backoff; after the configured limit the row becomes `failed` with `failure_reason` and reads report it as unavailable. Invalid JSON, missing fields, unsupported recommendations or citations to a rule absent from the snapshot are never stored. Redelivered tasks for a terminal investigation are no-ops. Retry counts, backoff and timeouts stay configuration, not Phase I numeric facts (TBD-12).
- Admin routes under `/api/v1/admin/investigations`: create, list by session and status, read by ID, and `POST /query`. The query route accepts A2A v1.0 JSON RPC `SendMessage` (one JSON RPC response) and `SendStreamingMessage` (SSE JSON RPC frames), forwards to the super agent over A2A, and supports an optional session filter. All routes require the existing authenticated middleware; the dashboard role model remains TBD-10. Missing evidence is answered by the agent, not a 404.
- The first implementation pass ships `internal/agents` starters, dependencies, optional LLM config and package tests only. Migration, repository, service, queue server split, admin handlers, router wiring and infra env rename remain tasks in the same OpenSpec change.

## Invariants still in force

- AI explains, never decides (Report §4.2.8, FR7, FR7.3; `mod:ai-agent`, `constraint:immutable-rules`). No code path from agent output to a decision or rule write.
- Collection reply never waits for persistence, rules or AI (NFR1), and ingestion, scoring and rules continue if the agent or dashboard is unavailable (NFR3, Table 4.10).
- Device-level signals only; no browsing history, behavioural profiling, label-trained classifiers or extensions (NFR7).
- TBD-6, TBD-7, TBD-10, TBD-11 and TBD-12 remain open. ADK Go, A2A topology, model provider, storage schema and admin query format are new decisions, not Phase I report findings.

## Sources

- Report §4.2.8 (AI investigation agent), §4.3.6 (detailed design), FR7 (FR7.1–FR7.3), FR7.3, NFR1–NFR3, NFR7, Tables 3.2, 4.4, 4.5, 4.7, 4.9, 4.10.
- KB docs `03-what-requirements.md`, `04-what-system-modules.md`, `05-what-interfaces-and-data.md`, `07-when-flow-timing-and-failures.md`, `09-development-backend.md`, `10-open-decisions-tbd.md`.
- OpenSpec change `add-ai-investigation-agent` in `browser-agent-specs`: `openspec/changes/add-ai-investigation-agent/design.md` lists ADK Go v2.11.0, A2A Go v2.9.0 and A2A v1.0 links.
- Code state: `browser-agent-backend/internal/agents` (starter package and tests), `browser-agent-backend/internal/config/config.go` (`LLM` section).
