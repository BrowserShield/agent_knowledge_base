# What — modules, risk, rules, decisions (Report §4.1–4.2)

## Four proposed elements (§1.4) → eleven modules (§4.2.1–4.2.11)

1. **Client JS module** (§4.2.1) — collects signals, packages them, never computes; holds a WebSocket for `session.blocked`; server-side interpretation can change without redeploying the client.
2. **Collection endpoint** (§4.2.2, http role) — `POST /v1/fingerprints`; auth, rate-limit, 1 MiB size and integrity checks; rejects **before compute**: 401 unauthenticated, 429 too-many-requests, 413 payload-too-large, 400 bad-request, 415 unsupported-media (Fig. 5.4); computes in-process, replies immediately with result + last known decision (from Redis), enqueues persistence.
3. **Deterministic compute engine** (§4.2.3, pure library, sync) — validate (missing ⇒ indicators) → normalise/range-check (out-of-bounds ⇒ indicators) → canonical digest + core digest → per-feature + aggregate entropy → risk score. Async companions: persist, similarity.
4. **Similarity engine** (§4.2.4, worker) — score 0–1 vs stored fingerprints, changed attributes, matched device ID; tolerant of drift. **Precise function not fixed in Phase I** (candidates: entropy-weighted [8], ThresholdFP [9]).
5. **Fraud rule engine** (§4.2.5) — versioned, immutable rules; dry-run mode; each evaluation records rule ID/version, fired, severity, evidence.
6. **Session monitor + decision logic** (§4.2.6) — baseline IP/User-Agent/location correlated with fingerprint continuity.
7. **Async workers** (§4.2.7) — Redis/asynq, two task servers (fast: critical+default; slow: low-priority AI/email), at-least-once with retries/backoff, archived tasks re-runnable, idempotency keys.
8. **AI investigation agent** (§4.2.8) — external LLM; explanation/anomaly summary/mitigation + analyst NL queries; low queue, max one open investigation per session; explains, never decides.
9. **Storage** (§4.2.9) — PostgreSQL system of record; Redis queue/session state/decision cache with expiry/pub-sub; Redis decisions rebuildable from PostgreSQL.
10. **Decision delivery** (§4.2.10) — decision record fields (session, outcome, rule ID+version, reason, evidence, package IDs, engine version, expiry) via next-reply headers, decision API, WebSocket push, dashboard.
11. **Dashboard** (§4.2.11) — role-based (analyst/admin), `/v1/admin/...` + live WS.

Scope (§1.6): in = client module, authenticated endpoint, compute/similarity/risk,
rules+session monitor+decisions+audit, AI agent+dashboard. Out = enforcement
by the protected application.

## Risk score (§4.2.3, Table 4.1)

`R = Σ wᵢ·sᵢ`, `wᵢ ≥ 0`, `Σwᵢ = 1`, range 0.0–1.0, weights configurable:

| Indicator | Meaning |
|---|---|
| s1 | Missing-feature fraction |
| s2 | Out-of-bounds fraction |
| s3 | Signal-group coverage shortfall |
| s4 | Entropy deficit (generic clients score high) |

Similarity does **not** enter risk — it feeds the rule engine. Weight defaults,
coverage conversion, weight normalisation and the entropy estimator are fixed
during implementation/evaluation — see `10-open-decisions-tbd.md`.

## Rules (Table 4.2) — evidence recorded per evaluation

| Rule | Condition (evidence) |
|---|---|
| Impossible travel | Locations unreachable within elapsed time (locations, timestamps) |
| Frequent device change | Many distinct digests for one account in a short window (digests, window) |
| Excessive login attempts | Count over threshold per account/IP (count, window) |
| Known automation signature | Matched signals listed as automation/headless (matched signals) |
| Low similarity on known account | Similarity below threshold (similarity score) |

## Decisions (Table 4.3) — thresholds configurable (§4.2.6)

| Outcome | When | Effect recorded |
|---|---|---|
| Allow | risk < challenge threshold, no high-severity rule | Record, no alert |
| Challenge | Mid-band risk, medium rule, or privacy-tool use only | Flag; recommend step-up verification |
| Block | risk > high threshold, or high-severity rule fired | Alert; recommend block; notify analyst |

Uncertain ⇒ Challenge, not Block. Privacy-tool use alone never blocks (max Challenge).
Outputs are recommendations — the protected application decides enforcement.
