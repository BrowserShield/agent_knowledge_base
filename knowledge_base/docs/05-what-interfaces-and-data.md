# What — interfaces and data (Report §4.3–4.4, Tables 4.5–4.9)

## Interfaces (Tables 3.2 / 4.5)

| Interface | Caller → callee | Purpose |
|---|---|---|
| `POST /v1/fingerprints` | Client JS module → http role | Submit signal package (+ package ID); receive digests/entropy/risk/indicators + last known session decision. HTTPS, ≤ 1 MiB. |
| `GET /v1/risk/session/{id}` | Protected app server → decision API | Read the recorded decision for a session. |
| `WS /v1/ws?session={id}` | Client ← server | Push `session.blocked` when a decision blocks the session (convenience only; enforcement is independent). |
| `/v1/admin/...` + `WS /v1/admin/ws` | Dashboard → admin APIs | Sessions/decisions/rules/audit views, overrides, config, live stream. |
| `/healthz`, `/readyz` | Operations | Liveness/readiness (already exist in backend `router/system.go`). |
| LLM service | AI agent → external LLM | Explanations and NL-query answers (low-priority queue). |

Request/response field names, auth scheme (API-key/token undecided), decision
header names, `session.blocked` payload format, dashboard auth/role model and
the stable JSON schemas are **deliberately undefined in Phase I**, to be fixed
during implementation (§4.3) — registered in `10-open-decisions-tbd.md`.
Duplicate submissions are harmless: package ID is the collection-event primary key.

## Data structures (Table 4.7)

CollectionEvent (package ID, session ID, canonical + core digest, normalised
signals, risk, entropy, client module version, collected/receipt times) ·
FingerprintRecord (canonical digest, normalised signals, per-feature +
aggregate entropy, engine version, first/last seen) · SimilarityResult
(compared digest, score, changed attributes, matched device ID) ·
RiskAssessment (score, per-indicator contributions, engine version) ·
Rule (rule ID, version, condition, severity — never edited) · RuleEvaluation
(rule ID+version, fired, severity, evidence) · DecisionRecord (decision ID,
session, outcome, rule ID+version, reason, evidence, package IDs, engine
version, dry-run flag, created/expiry) · SessionRecord (baseline IP/UA/location,
linked digest, anomaly flags, status) · AlertRecord (session, decision, outcome,
risk, rule hits, AI explanation, recommendation, analyst status) ·
InvestigationRecord (session, requester, status, summary, model ID, times) ·
AuditLog (actor, action, target, timestamp).

## Storage split (Tables 4.9, §4.4.3)

| Store | Holds | Role |
|---|---|---|
| PostgreSQL (system of record) | `collection_events` (package_id PK), `fingerprints` (digest PK), `sessions`, `rules` (rule_id+version), `decisions` (expires_at), `alerts`, `investigations`, `audit_log` | Durable truth; Redis decisions rebuildable from here |
| Redis | asynq queues, active-session state, decision cache with expiry, pub/sub for WS delivery | Speed + async plumbing; cached decisions answer replies without a DB query |

Security/privacy (§4.7): HTTPS + auth + rate-limit + integrity + 1 MiB cap ·
non-invasive device-level collection only · auditability and immutable rules ·
role-based dashboard · bounded AI authority · fairness for privacy-tool users.
Platform: Linux or Docker, ≥ 4 GB RAM + 2-core 2 GHz per node, Go single
binary, any modern browser (Win/macOS/Linux/Android/iOS) (Table 3.3, §3.2.4).
