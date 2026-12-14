# Where — actors, architecture, DFDs, deployment (Report §3.2, §4.1, §4.6, Ch.5)

## Who interacts (Table 3.1, Fig. 4.2)

| Actor | Interaction |
|---|---|
| End user | Fingerprinted transparently via embedded JS; never interacts directly. |
| Security analyst | Views alerts/risk, investigates, NL-queries the AI agent, overrides/expires decisions. |
| System administrator | Configures rules/thresholds, monitors health/queues/workers, re-runs archived tasks. |
| Application developer | Integrates the client module; reads decisions via the decision API. |

Product perspective (§3.2.1): BrowserShield sits **beside** a protected web
application — embedded JS submits packages over HTTPS; the app's own server
reads the decision API and enforces; analysts/admins use the dashboard.
The enforcement boundary is explicit in Fig. 4.2 / Fig. 5.1.

## System structure (§4.1.1, Fig. 4.1) — seven parts

Client module · collection endpoint (http role) · compute engine (pure
library) · task queue + workers (Redis/asynq) · fraud engine + session monitor ·
AI agent · storage/delivery/dashboard (PostgreSQL/Redis/WebSocket).

## DFDs (Ch.5) — where each process sits

- **Level 0 (Fig. 5.1):** process 1.0 BrowserShield; entities — End User Browser
  (signals in), Security Analyst (alerts/scores/explanations out, NL queries in),
  Protected Web App (risk verdict out), System Admin (rules/thresholds/config in).
- **Level 1 (Fig. 5.2):** 1.0 Collection & Ingestion · 2.0 Fingerprint
  Processing · 3.0 Fraud Detection & Session Monitoring · 4.0 AI Investigation ·
  5.0 Dashboard & Query. Stores: **D1 Task Queue (Redis)**, **D2 Fingerprint
  Store**, **D3 Session/Decision/Alert Store**, **D4 Cache (Redis)**.
  1.0 replies with digests/risk + last decision from D4 and enqueues persist to
  D1; 2.0 reads/writes D2 and passes risk+similarity to 3.0; 3.0 writes alerts to
  D3 and pushes decisions over WS; 4.0 turns flagged D3 alerts into explanations for 5.0.
- **Level 2 (Fig. 5.3, expands 2.0):** sync 2.1 Validate → 2.2 Normalise &
  Range-Check → 2.3 Compute Canonical Digest → 2.4 Compute Entropy → 2.5 Compute
  Risk Score (reads weights config) → reply; async: persist task → 2.6 Persist
  Fingerprint (D2) → 2.7 Score Similarity (reads D2) → 3.0.

## Deployment (§4.6, §3.2.4)

One Go binary, two roles (http, worker). Demo/default: one process runs both.
Scale-out: http-only replicas (collection + WS) and worker-only replicas
(background analysis) over **one shared PostgreSQL + one shared Redis**.
Server: Linux or Docker, ≥ 4 GB RAM, 2-core 2 GHz per node. Client: JS module
in any modern browser on Win/macOS/Linux/Android/iOS. LLM is an external service.
