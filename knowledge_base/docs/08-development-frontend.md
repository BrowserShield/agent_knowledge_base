# 08 — Development support: Frontend (Findings)

> Source: Phase I report §4.2.1 (client module), §4.2.10–4.2.11 (delivery, dashboard), §3.3.1, Table 3.1, §4.3 (TBDs). Spec seed: `browser-agent-specs/openspec/specs/frontend/client-signal-collection/spec.md`.
> Status of the FE repo: `browser-agent-fe/` is still an empty local placeholder — **no FE repo exists yet**. This doc is the build map for when it is created.

## FE surface 1 — Client signal-collection module (§4.2.1, FR1)

What to build:

| Finding | Requirement for FE |
|---|---|
| Collects non-invasive device-level signals only (FR1.1/FR1.3, NFR7) | Collect: browser, OS, screen, hardware, Canvas, WebGL, Audio, network. Nothing about browsing history or behaviour (that is an explicit research-gap response, Table 2.3) |
| Client packages, never computes (FR1.2) | The module must **not** hash, score, or interpret signals. It packages raw collected values + a `packageID` and submits them. All interpretation is server-side ([04](04-what-system-modules.md) §4.2.3), so server changes never need a client redeploy |
| No extension, no native software (§4.2.1) | Plain JavaScript module embedded in the protected app's pages; runs in any modern browser (Windows/macOS/Linux/Android/iOS, §3.2.4) |
| End users are fingerprinted transparently (Table 3.1) | No end-user UI, no consent-style prompts in scope; collection is silent and non-invasive |
| Submission contract (§4.2.2, §4.3) | HTTPS POST of the package, **≤ 1 MiB** — the collector must be payload-disciplined. `packageID` must be stable and unique per submission (it is the idempotency key, FR4.1) |
| Receives immediate reply (§4.2.2) | Parse digests/risk/indicators + last known session decision (also in response **headers** — header names are a Phase I TBD, §4.3) |
| Holds a WebSocket (§4.2.1, §4.2.10) | Open `WS /v1/ws?session={id}` and handle `session.blocked` pushes. **Payload format is TBD** (§4.3) — build against the decision fields in Table 4.7, expect the exact schema in implementation |

Why this shape matters to FE decisions:

- Because the client never computes, FE must resist "helpful" client-side hashing/compression-scoring shortcuts — any client-side transformation that changes values breaks server determinism (§4.2.3, FR3.5).
- Because Canvas/WebGL/Audio APIs may be unavailable or blocked, collection must degrade per-signal (missing features become server-side indicators, FR3.1), not fail the whole package.
- Privacy-tool users must never be blocked by the client alone: uncertain → challenge, privacy-tool-only → max challenge (§4.2.6). The client surfaces the server decision; it does not decide.

## FE surface 2 — Role-based dashboard (§4.2.11, FR8)

Built against `/v1/admin/...` APIs + `WS /v1/admin/ws` live stream. Two roles (Table 3.1); dashboard auth/role model is a §4.3 TBD.

| Screen / area | For | Report basis |
|---|---|---|
| Alerts & risk list/detail | Analyst | View alerts/risk, investigate flagged sessions (FR8.1) |
| Session & decision detail | Analyst | DecisionRecord fields: outcome, ruleID+version, reason, evidence, expiry (Table 4.7) |
| AI investigation panel | Analyst | Explanation, anomaly summary, mitigation advice + natural-language queries (FR7.1/FR7.2) — display only; AI never decides (§4.2.8) |
| Override / expire decision | Analyst | Analyst override/expire, audit-logged (FR8.2, §4.2.10) |
| Rules & thresholds configuration | Admin | Configure rules/thresholds (new immutable versions, §4.2.5) |
| Operations: health, queues, workers | Admin | Monitor health/queues/workers; re-run archived tasks (§4.2.11) |
| Audit log viewer | Both | Rule changes, overrides/expiries, analyst actions (FR8.3) |
| Live stream | Both | `WS /v1/admin/ws` real-time updates (§4.2.11) |

## Suggested FE build order (derived from report flow §4.1.4 / Fig 5.4)

1. Collector package: collect signals → build package with `packageID` → submit → handle reply/headers + rejection codes (401/429/413/400/415 are terminal for that submission).
2. WS client: subscribe `session.blocked`, surface a non-enforcing notice (enforcement is the protected app's job, §4.1.3 — the dashboard/client must not present a push as "you are blocked by BrowserShield" enforcement).
3. Dashboard read-only views (alerts, sessions, decisions, audit) over `/v1/admin/...`.
4. Dashboard actions: override/expire, NL-query AI panel, rule/threshold admin, ops/re-run. Each action lands only when the backend + spec for it exists (specs-first, see [09](09-development-backend.md)).

## FE open TBDs (do not invent)

Package JSON schema, header names, `session.blocked` payload, dashboard auth/role model — all deliberately undefined in Phase I (§4.3). Register: [10-open-decisions-tbd.md](10-open-decisions-tbd.md).
