# 09 — Development support: Backend (Findings)

> Source: Phase I report §4.2.2–4.2.11, Tables 4.4/4.7/4.9/4.10. Spec seed: `browser-agent-specs/openspec/specs/backend/fingerprint-collection/spec.md`. Backend repo state below was **verified on disk** in `browser-agent-backend/` (Go template: Echo router, pgx, asynq, tern migrations).

## Verified current backend state (reuse, don't reinvent)

- Router (`internal/router/router.go`): global middleware chain RateLimit, RequestTimeout, bodyLogger; api group adds CacheControl + **Idempotency** middleware — directly reusable for FR2/FR4.1 boundary behaviour.
- System routes already exist (`internal/router/system.go`): `GET /healthz`, `GET /readyz`, `GET /status`, `GET /docs` — matches the report's `/healthz` `/readyz` interfaces (Table 4.5). No new health work needed.
- **No fingerprint code exists yet** (search finds no fingerprint handler/service; only unrelated hits). Every BrowserShield feature below is new work inside the existing template layers.
- Layers ready to receive it: `internal/{handler,service,repository,model,middleware,router,config,database,cache,lib,errs,validation}`; `internal/lib/job` (asynq job queue), `internal/database/migrations` (tern), manual DI wiring in `cmd/browser-agent-backend`.

## Finding → backend target map

"Target" = where the finding lands in this repo's conventions (handler → service → repository; jobs via `lib/job`; schema via tern migration). Targets are proposals derived from the report modules, not existing code.

| Report finding | Backend target (existing convention) |
|---|---|
| Collection endpoint §4.2.2: `POST /v1/fingerprints`, auth + rate-limit + ≤1 MiB + integrity, reject **before compute** with 401/429/413/400/415 | New route group in `internal/router` + handler in `internal/handler`; boundary checks as middleware/handler guards reusing RateLimit + Idempotency; rejection codes exactly per Fig 5.4 |
| Compute engine §4.2.3: pure, deterministic stages (validate → normalise/range-check → canonical+core digest → entropy → risk), engine version recorded on every result | New pure package under `internal/service` (or `internal/fingerprint`) with **no DB/HTTP deps**, so HTTP and worker replicas produce identical output (FR3.5/NFR4). Version constant lives here; every `CollectionEvent`/`RiskAssessment` stores it |
| Risk formula §4.2.3: `R = Σ wᵢ·sᵢ`, s1 missing-fraction, s2 out-of-bounds-fraction, s3 coverage shortfall, s4 entropy deficit; similarity **excluded** | Compute package; weights as config, normalised to Σw=1. **Weight values themselves are TBD** (calibrated in evaluation, §4.2.3) — ship config plumbing + named indicators, not invented defaults |
| Persist §4.2.7 (FR4.1): one record per `packageID`, duplicates harmless | Repository method on PostgreSQL (`collection_events.package_id` PK, Table 4.9) via pgx; tern migration adds the Table 4.9 schema (`fingerprints` PK digest, `sessions`, `rules`, `decisions`, `alerts`, `investigations`, `audit_log`) |
| Similarity §4.2.4: score 0–1, changed attributes, matched device ID; **function not fixed in Phase I** | Worker-side service reading stored fingerprints (DFD 2.7); implement behind an interface with the two report candidates documented (entropy-weighted [8], ThresholdFP difference [9]) in [10](10-open-decisions-tbd.md) — pick via spec change, not silently |
| Rules §4.2.5: five versioned **immutable** rules + dry-run; every evaluation records ruleID/version/fired/severity/evidence | `rules` table (`rule_id+version` PK, never edited — new version row on change) + evaluation service; dry-run flag on evaluations (Table 4.7) reusing the same code path with decision effect disabled |
| Session monitor §4.2.6: baseline IP/UA/location correlated with fingerprint continuity | `sessions` repository (PostgreSQL + Redis active state); continuity check joins similarity output before flagging anomalies (Wi-Fi→mobile ≠ hijack when fingerprint continuous) |
| Decisions §4.2.6/§4.2.10: Allow/Challenge/Block; record outcome+rule version+reason+evidence+expiry; deliver 4 ways | Decision service writes `decisions` (PG) + Redis expiry entry; delivery: (1) next-reply headers (cached read, §4.2.2), (2) `GET /v1/risk/session/{id}` handler, (3) Redis pub/sub → WS `session.blocked` gateway, (4) dashboard `/v1/admin/...` |
| Async tasks §4.2.7 Table 4.4: 6 tasks, asynq over Redis, fast (critical/default) + slow (low) servers, at-least-once + idempotency keys, retry/backoff, archived re-runnable | `internal/lib/job`: register Persist/MatchSimilarity/EvaluateRules/ExpireDecision (fast server) and AI-investigation/NotifyEmail (slow server) with the Table 4.4 idempotency keys verbatim |
| AI investigation §4.2.8: external LLM explains, **never decides**; low queue, max one open per session; LLM down ⇒ pipeline continues | Job handler calling an LLM client interface; results stored as `investigations` only. No code path from AI output to decision outcome — keep it that way structurally (separate service, no decision-writer dependency) |
| Dashboard/admin §4.2.11, FR8: role-based `/v1/admin/...` + WS live stream, overrides/expires, rule/threshold config, ops, audit log | Admin handlers + router group; audit-log repository writes on rule changes, overrides/expiries, analyst actions (FR8.3) |
| Health §3.2/4.5 | Already present (`/healthz`, `/readyz`) — extend readiness to PG/Redis checks if not already covered |
| Single Go binary, http+worker roles §4.6 | `cmd/browser-agent-backend` already builds one binary; role split = run HTTP handlers only (http replica), job workers only (worker replica), or both (default/demo) |

## Backend invariants to protect in code (from findings, not preference)

1. **Reply never waits** (NFR1): the `POST /v1/fingerprints` handler path ends after compute + cached-decision read + enqueue. No DB write, rule evaluation, or LLM call on the request path.
2. **Reject before compute** (FR2.4): auth/rate/size/integrity failures return 401/429/413/400/415 without touching the compute package.
3. **Determinism** (FR3.5/NFR4): compute package is pure; same package + engine version ⇒ same digests/entropy/risk on any replica. No clocks, randomness, map-order dependence, or float non-determinism leaking in.
4. **Similarity ∉ risk** (§4.2.3): similarity feeds the low-similarity rule only. Keeping it out of the risk sum is a report decision, not an oversight.
5. **Immutability**: rule rows and recorded evaluations/decisions are append-only; corrections are new versions (FR5.2). This is what makes every alert traceable (NFR5).
6. **Decide, don't enforce** (§4.1.3): backend records/delivers decisions (incl. WS push). It must never revoke app sessions or deny app requests — that boundary is the protected app's.
7. **Bounded AI** (FR7.3): AI output can annotate an alert; it cannot create, change, or expire a decision.

## How backend work proceeds (repo rules)

Specs-first in the tracked OpenSpec store (`browser-agent-backend/openspec/`, seeds: backend `fingerprint-collection`), then code. Gates from `AGENTS.md`: `task test` and `openspec validate --all` must pass. Locked skills live as tracked copies under `.agents/skills` — do not edit them in place; change the upstream `browser-agent-skills` repo and copy the skill folder in.

## Implementation note after Phase I

OpenSpec change `add-ai-investigation-agent` bootstrapped `browser-agent-backend/internal/agents` (super and investigation ADK Go agents with A2A JSON RPC and SSE, plus read-only evidence tool ports and optional LLM config). Database, repository, queue worker, admin handlers and router wiring remain tasks in that change. The decisions are recorded in [11-implementation-decisions.md](11-implementation-decisions.md); the report target row above still describes the target map.
