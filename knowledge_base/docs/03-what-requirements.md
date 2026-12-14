# What — requirements (Report Ch.3, Tables 3.4–3.5)

## Functional requirements (§3.5)

| ID | Requirement | Key sub-requirements |
|---|---|---|
| FR1 | Collect non-invasive device-level signals and package them for submission | FR1.1 signal set (browser, OS, screen, hardware, Canvas, WebGL, Audio, network); FR1.2 client only packages, never computes; FR1.3 no extensions/native software. |
| FR2 | Authenticate, rate-limit and integrity-check every collection request | FR2.3 payload ≤ 1 MiB; FR2.4 boundary failures are rejected **before** any computation. |
| FR3 | Deterministic compute: canonical + core digests, entropy, explainable risk 0–1 | FR3.1 validate/normalise/range-check (missing/out-of-bounds become indicators); FR3.5 identical input + engine version ⇒ identical output on any replica. |
| FR4 | Persist fingerprints and score similarity to stored fingerprints | FR4.1 one record per package ID (idempotent); FR4.2 similarity 0–1, changed attributes, matched device ID. |
| FR5 | Versioned fraud rules + session monitoring | FR5.2 rule versions immutable (change = new version); FR5.3 dry-run evaluates without affecting decisions; FR5.4 session baseline (IP, User-Agent, location) correlated with fingerprint continuity. |
| FR6 | Record allow/challenge/block decisions with evidence and deliver them | FR6.2 decision record = session, outcome, rule ID+version, reason, evidence snapshot, package IDs, engine version, expiry; FR6.3 delivery via reply headers, decision API, WebSocket, dashboard. |
| FR7 | AI investigation: explanations, mitigation advice, natural-language queries | FR7.3 AI explains but **never makes or changes decisions**. |
| FR8 | Role-based dashboard with overrides and audit | FR8.2 analyst override/expire; FR8.3 audit log of rule changes, overrides/expiries, analyst actions. |

## Non-functional requirements (Table 3.5)

| ID | Requirement in one line |
|---|---|
| NFR1 | Collection reply never waits for DB, rules or AI (async processing). |
| NFR2 | Horizontal scaling: http-only and worker-only replicas over shared PostgreSQL + Redis. |
| NFR3 | Reliability: idempotent retries; ingestion and rules continue if AI/dashboard are down. |
| NFR4 | Determinism (same as FR3.5). |
| NFR5 | Explainability: every alert traces to a rule version, signal and threshold. |
| NFR6 | Security: HTTPS, auth, rate-limit, integrity, 1 MiB cap. |
| NFR7 | Privacy: device-level signals only, no extensions/native software. |
| NFR8 | Portability: Linux/Docker server, any modern browser client. |

## Constraints (§3.2.5) — treat as fixed

Single Go service, one binary with http + worker roles · PostgreSQL is the
system of record · Redis = asynq queue + cache + pub/sub state · JS client
module only · HTTPS, ≤ 1 MiB · deterministic per input + engine version ·
rule versions immutable · AI shall not make or alter decisions.

## Assumptions (§3.2.6) — integration must provide

Protected app integrates the client module and enforces decisions itself ·
PostgreSQL/Redis reachable (temporary unavailability tolerated, §4.5) ·
external LLM service available for explanations · browser exposes JS +
Canvas/WebGL/Audio · engine version recorded on every result keeps results
reproducible. Scope in/out is §1.6 (see `04-what-system-modules.md`).
